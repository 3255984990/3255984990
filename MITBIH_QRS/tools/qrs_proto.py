"""Python prototype of the adaptive QRS detector (used to tune before porting to MATLAB)."""
import sys, os, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'pylibs'))
from scipy.signal import butter, filtfilt
import wfdb

BEAT_SYMBOLS = {'N','L','R','a','V','F','J','A','S','E','j','/','Q','B','?','!','e','n','f','r'}
DEV = ['101','106','108','109','112','114','115','116']
TEST = ['100','103','105','111','113','117']


def find_candidates(y, min_sep):
    loc = (y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])
    idx = np.flatnonzero(loc) + 1
    keep = []
    for i in idx:
        if keep and i - keep[-1] < min_sep:
            if y[i] > y[keep[-1]]:
                keep[-1] = i
        else:
            keep.append(i)
    return np.asarray(keep, dtype=int)


def qrs_detect(ecg, fs, p=None):
    if p is None:
        p = {}
    bp = p.get('bp', (5.0, 15.0))
    order = p.get('order', 2)
    integ_win = p.get('integ_win', 0.15)
    refractory = p.get('refractory', 0.20)
    init_win = p.get('init_win', 2.0)
    alpha1 = p.get('alpha1', 0.25)
    alpha2 = p.get('alpha2', 0.5)
    sb_factor = p.get('sb_factor', 1.66)
    sb_alpha = p.get('sb_alpha', 0.5)
    spki_w = p.get('spki_w', 0.125)
    npki_w = p.get('npki_w', 0.125)
    twave_win = p.get('twave_win', 0.36)
    twave_ratio = p.get('twave_ratio', 0.5)
    replace_ratio = p.get('replace_ratio', 1.5)
    dom_win = p.get('dom_win', 0.25)
    dom_ratio = p.get('dom_ratio', 2.0)
    cand_sep = p.get('cand_sep', 0.08)
    r_before = p.get('r_before', 0.15)
    r_after = p.get('r_after', 0.05)
    max_gap = p.get('max_gap', 3.5)
    enable_searchback = p.get('searchback', True)
    enable_twave = p.get('twave', True)

    fs = float(fs)
    x = np.asarray(ecg, dtype=float)
    # band-pass filter, zero phase
    b, a = butter(order, np.array(bp) / (fs / 2), btype='bandpass')
    xf = filtfilt(b, a, x)
    # 5-point derivative
    d = np.convolve(xf, np.array([1.0, 2.0, 0.0, -2.0, -1.0]) / 8.0, mode='same')
    sq = d * d
    m = max(1, int(round(integ_win * fs)))
    integ = np.convolve(sq, np.ones(m) / m, mode='same')

    cand = find_candidates(integ, max(1, int(round(cand_sep * fs))))
    n_cand = len(cand)
    cand_val = integ[cand]
    # local slope magnitude (for T-wave discrimination)
    slope = np.empty(n_cand)
    for k, idx in enumerate(cand):
        a0 = max(0, idx - int(round(0.06 * fs)))
        a1 = min(len(d), idx + int(round(0.06 * fs)) + 1)
        slope[k] = np.max(np.abs(d[a0:a1]))

    # ---- initialize thresholds from the first init_win seconds ----
    init_n = int(round(init_win * fs))
    in_init = cand <= init_n
    if np.any(in_init):
        SPKI = float(np.max(cand_val[in_init]))
        NPKI = float(np.mean(cand_val[in_init]))
    else:
        SPKI = float(np.max(integ[:max(init_n, 1)]))
        NPKI = float(np.mean(integ[:max(init_n, 1)]))
    if NPKI >= SPKI:
        NPKI = 0.5 * SPKI

    refr_n = int(round(refractory * fs))
    twave_n = int(round(twave_win * fs))
    th1_trace = np.empty(n_cand)
    accepted = []          # candidate indices
    accepted_slope = []
    last_idx = -10**12
    last_slope = np.inf
    last_val = 0.0
    last_k = -1
    decision = np.zeros(n_cand, dtype=int)  # 0 below threshold, 1 accepted, 2 refractory, 3 T-wave, 4 replaced
    for k in range(n_cand):
        idx = cand[k]
        val = cand_val[k]
        th1 = NPKI + alpha1 * (SPKI - NPKI)
        th1_trace[k] = th1
        if val > th1:
            if idx - last_idx < refr_n:
                # A much stronger peak arriving within the refractory period
                # supersedes an earlier small bump (common with baseline noise).
                if replace_ratio > 0 and accepted and k > 0 and val >= replace_ratio * last_val:
                    accepted.pop()
                    decision[last_k] = 4
                    accepted.append(k)
                    decision[k] = 1
                    last_idx = idx
                    last_slope = slope[k]
                    last_val = val
                    last_k = k
                    SPKI = (1 - spki_w) * SPKI + spki_w * val
                else:
                    decision[k] = 2
                continue
            is_t = False
            if enable_twave and idx - last_idx < twave_n:
                if slope[k] < twave_ratio * last_slope:
                    is_t = True
            if is_t:
                decision[k] = 3
                NPKI = (1 - npki_w) * NPKI + npki_w * val
                continue
            decision[k] = 1
            accepted.append(k)
            last_idx = idx
            last_slope = slope[k]
            last_val = val
            last_k = k
            SPKI = (1 - spki_w) * SPKI + spki_w * val
        else:
            NPKI = (1 - npki_w) * NPKI + npki_w * val

    # ---- search-back over long RR gaps ----
    if enable_searchback and len(accepted) > 0:
        acc = list(accepted)
        for _ in range(20):
            times = cand[acc]
            # build list including virtual boundary at 0 and end
            rr_all = np.diff(times)
            if len(rr_all) < 2:
                rr_ref = np.median(rr_all) if len(rr_all) else np.inf
            else:
                rr_ref = np.median(rr_all)
            inserted = False
            # only search interior gaps (between accepted beats)
            for j in range(len(acc) - 1):
                t0 = times[j]
                t1 = times[j + 1]
                gap = t1 - t0
                if gap <= sb_factor * rr_ref or gap > max_gap * fs:
                    continue
                lo = t0 + refr_n
                hi = t1 - refr_n
                if hi <= lo:
                    continue
                mask = (cand > lo) & (cand < hi)
                kk = np.flatnonzero(mask)
                if len(kk) == 0:
                    continue
                # candidate must be below th1 (otherwise would have been accepted)
                # and above sb_alpha * local th1
                good = kk[cand_val[kk] > sb_alpha * th1_trace[kk]]
                if len(good) == 0:
                    continue
                # choose the largest
                kbest = good[np.argmax(cand_val[good])]
                # do not insert if this was classified as T wave relative to left beat
                # (use slope check)
                if enable_twave:
                    # find previous accepted beat slope
                    prev_k = acc[0:j + 1][-1]
                    # print lengths
                    pass
                acc.append(int(kbest))
                acc.sort()
                inserted = True
                break
            if not inserted:
                break
        accepted = acc

    accepted = sorted(set(accepted))
    # ---- dominance suppression: a weak bump shortly before a much stronger
    #      peak is treated as a P-wave/noise rather than a separate QRS ----
    win_n = int(round(dom_win * fs))
    if dom_ratio > 1 and len(accepted) > 1:
        keep = []
        for k in accepted:
            keep.append(int(k))
            while len(keep) >= 2:
                k1, k2 = keep[-2], keep[-1]
                if cand[k2] - cand[k1] <= win_n and cand_val[k2] >= dom_ratio * cand_val[k1]:
                    keep.pop(-2)
                else:
                    break
        accepted = keep
    # ---- refine R locations on the band-passed signal ----
    rb = int(round(r_before * fs))
    ra = int(round(r_after * fs))
    rlocs = []
    for k in accepted:
        idx = cand[k]
        a0 = max(0, idx - rb)
        a1 = min(len(xf), idx + ra + 1)
        if a1 <= a0:
            continue
        rlocs.append(a0 + int(np.argmax(np.abs(xf[a0:a1]))))
    rlocs = np.asarray(sorted(set(rlocs)), dtype=int)
    # merge detections closer than 0.1 s
    merge_n = int(round(0.10 * fs))
    if len(rlocs) > 1:
        merged = [rlocs[0]]
        for r in rlocs[1:]:
            if r - merged[-1] < merge_n:
                # keep the one closer to an integration peak? keep the one with bigger |xf|
                if abs(xf[r]) > abs(xf[merged[-1]]):
                    merged[-1] = r
            else:
                merged.append(r)
        rlocs = np.asarray(merged, dtype=int)

    debug = {
        'filtered': xf, 'derivative': d, 'squared': sq, 'integrated': integ,
        'candidates': cand, 'candidate_values': cand_val, 'threshold1': th1_trace,
        'accepted_candidate_idx': np.asarray(accepted, dtype=int),
        'decision': decision, 'slope': slope,
    }
    return rlocs, debug


def match_one_to_one(det, ref, fs, tol=0.15):
    """Global greedy min-error one-to-one matching."""
    det = np.asarray(det, dtype=float)
    ref = np.asarray(ref, dtype=float)
    tol_n = tol * fs
    pairs = []
    # two-pointer window
    j0 = 0
    for i, r in enumerate(ref):
        while j0 < len(det) and det[j0] < r - tol_n:
            j0 += 1
        j = j0
        while j < len(det) and det[j] <= r + tol_n:
            pairs.append((abs(det[j] - r), i, j))
            j += 1
    pairs.sort(key=lambda t: (t[0], t[1], t[2]))
    used_ref = set()
    used_det = set()
    matches = []
    for err, i, j in pairs:
        if i in used_ref or j in used_det:
            continue
        used_ref.add(i)
        used_det.add(j)
        matches.append((i, j, err))
    tp = len(matches)
    fn = len(ref) - tp
    fp = len(det) - tp
    return tp, fp, fn, matches


def load_record(rec, data_dir):
    pre = os.path.join(data_dir, rec)
    hdr = wfdb.rdheader(pre)
    labels = [s for s in hdr.sig_name]
    ch = labels.index('MLII') if 'MLII' in labels else 0
    sig = wfdb.rdrecord(pre, channels=[ch]).p_signal[:, 0]
    ann = wfdb.rdann(pre, 'atr')
    ref = np.array([int(s) for s, sym in zip(ann.sample, ann.symbol) if sym in BEAT_SYMBOLS], dtype=int)
    return sig, hdr.fs, ref, labels[ch]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--records', default='all')
    ap.add_argument('--params', default='')
    args = ap.parse_args()
    data_dir = os.path.join(HERE, '..', 'data', 'mitdb')
    if args.records == 'all':
        recs = DEV + TEST
    elif args.records == 'dev':
        recs = DEV
    elif args.records == 'test':
        recs = TEST
    else:
        recs = args.records.split(',')
    p = {}
    if args.params:
        for kv in args.params.split(','):
            k, v = kv.split('=')
            p[k] = float(v)
    tot_tp = tot_fp = tot_fn = tot_ref = 0
    print(f"{'rec':>4} {'Nref':>5} {'TP':>5} {'FP':>4} {'FN':>4} {'Se%':>7} {'PPV%':>7} {'DER%':>7} {'ndet':>5}")
    for rec in recs:
        sig, fs, ref, chname = load_record(rec, data_dir)
        det, dbg = qrs_detect(sig, fs, p)
        tp, fp, fn, matches = match_one_to_one(det, ref, fs)
        se = 100 * tp / (tp + fn) if tp + fn else 100
        ppv = 100 * tp / (tp + fp) if tp + fp else 100
        der = 100 * (fp + fn) / len(ref) if len(ref) else 0
        print(f"{rec:>4} {len(ref):>5} {tp:>5} {fp:>4} {fn:>4} {se:>7.2f} {ppv:>7.2f} {der:>7.2f} {len(det):>5}  {chname}")
        tot_tp += tp; tot_fp += fp; tot_fn += fn; tot_ref += len(ref)
    se = 100 * tot_tp / (tot_tp + tot_fn)
    ppv = 100 * tot_tp / (tot_tp + tot_fp)
    der = 100 * (tot_fp + tot_fn) / tot_ref
    print(f"TOTAL Nref={tot_ref} TP={tot_tp} FP={tot_fp} FN={tot_fn} Se={se:.2f}% PPV={ppv:.2f}% DER={der:.2f}%")


if __name__ == '__main__':
    main()
