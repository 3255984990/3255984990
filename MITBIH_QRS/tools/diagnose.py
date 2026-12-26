import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'pylibs'))
sys.path.insert(0, HERE)
import qrs_proto as qp

data_dir = os.path.join(HERE, '..', 'data', 'mitdb')
recs = sys.argv[1].split(',') if len(sys.argv) > 1 else ['108', '105']
p = {}
if len(sys.argv) > 2 and sys.argv[2]:
    for kv in sys.argv[2].split(','):
        k, v = kv.split('=')
        p[k] = float(v)
for rec in recs:
    sig, fs, ref, ch = qp.load_record(rec, data_dir)
    det, dbg = qp.qrs_detect(sig, fs, p)
    tp, fp, fn, matches = qp.match_one_to_one(det, ref, fs)
    matched_ref = set(i for i, j, e in matches)
    matched_det = set(j for i, j, e in matches)
    fp_idx = [j for j in range(len(det)) if j not in matched_det]
    fn_idx = [i for i in range(len(ref)) if i not in matched_ref]
    print('==', rec, 'nref', len(ref), 'ndet', len(det), 'FP', len(fp_idx), 'FN', len(fn_idx))
    # FP categorized: after a matched reference? distance to closest ref
    if fp_idx:
        ft = det[fp_idx] / fs
        dists = []
        for t in det[fp_idx]:
            dists.append((np.min(np.abs(ref - t)), int(np.argmin(np.abs(ref - t)))))
        rel = np.array([t - ref[i] for (d, i), t in zip(dists, det[fp_idx])])
        print('  FP time(min,max):', ft.min(), ft.max(), ' first 10 FP (t, rel-to-nearest-ref, dist):')
        for k in range(min(10, len(fp_idx))):
            print('   %.3f rel %.3f abs %.3f' % (ft[k], rel[k], dists[k][0] / fs))
        # histogram of relative position
        bins = [-2, -0.4, -0.2, -0.15, 0, 0.15, 0.2, 0.4, 0.6, 2]
        h, _ = np.histogram(det[fp_idx] / fs - ref[np.array([i for _, i in dists])] / fs, bins=bins)
        print('  FP rel hist', bins, h)
        # RR of FP-only
        print('  FP times sample:', np.round(ft[:20], 2))
    if fn_idx:
        fn_t = ref[fn_idx] / fs
        print('  FN time(min,max):', fn_t.min(), fn_t.max(), 'first 10:', np.round(fn_t[:10], 2))
        # nearest detection distance
        dd = [np.min(np.abs(det - r)) / fs for r in ref[fn_idx]]
        print('  FN nearest det abs dist (s) first 10:', np.round(dd[:10], 3), 'median', np.median(dd))
    # amplitude stats of accepted vs FP
    acc = dbg['accepted_candidate_idx']
    vals = dbg['candidate_values']
    th = dbg['threshold1']
    # map candidate index to value ratio
    cand = dbg['candidates']
    # nearest candidate for each detection
    def near_ratio(d):
        k = np.argmin(np.abs(cand - d))
        return vals[k] / th[k], vals[k]
    if fp_idx:
        fp_ratios = [near_ratio(d)[0] for d in det[fp_idx]]
        print('  FP integ/th1 ratio: median %.2f min %.2f max %.2f' % (np.median(fp_ratios), np.min(fp_ratios), np.max(fp_ratios)))
    if fn_idx:
        fn_ratios = []
        for r in ref[fn_idx]:
            k = np.argmin(np.abs(cand - r))
            fn_ratios.append(vals[k] / th[k])
        print('  FN nearest cand integ/th1 ratio: median %.2f min %.2f max %.2f' % (np.median(fn_ratios), np.min(fn_ratios), np.max(fn_ratios)))
