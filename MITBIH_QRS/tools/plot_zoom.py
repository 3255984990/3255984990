import sys, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'pylibs'))
sys.path.insert(0, HERE)
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import qrs_proto as qp

data_dir = os.path.join(HERE, '..', 'data', 'mitdb')
out_dir = os.path.join(HERE, '..', 'results', 'diagnostics')
os.makedirs(out_dir, exist_ok=True)

specs = [('108', 126.2, 128.0), ('108', 148.0, 151.3), ('105', 332.0, 334.0), ('105', 849.5, 852.8),
         ('116', 100.0, 104.0), ('105', 1029.0, 1031.5)]
for rec, t0, t1 in specs:
    sig, fs, ref, ch = qp.load_record(rec, data_dir)
    det, dbg = qp.qrs_detect(sig, fs, {})
    n0, n1 = int(t0 * fs), int(t1 * fs)
    t = np.arange(n0, n1) / fs
    fig, axes = plt.subplots(3, 1, figsize=(14, 8), sharex=True)
    axes[0].plot(t, sig[n0:n1], 'b-', lw=0.8, label='raw ECG')
    axes[0].plot(det[(det >= n0) & (det <= n1)] / fs, sig[det[(det >= n0) & (det <= n1)]], 'ro', label='detected')
    axes[0].plot(ref[(ref >= n0) & (ref <= n1)] / fs, sig[ref[(ref >= n0) & (ref <= n1)]], 'gx', ms=10, mew=2, label='reference')
    axes[0].set_ylabel('mV'); axes[0].legend(loc='upper right'); axes[0].grid(alpha=.3)
    axes[1].plot(t, dbg['filtered'][n0:n1], 'b-', lw=0.8)
    axes[1].set_ylabel('bandpass'); axes[1].grid(alpha=.3)
    tc = dbg['candidates'] / fs
    m = (tc >= t0) & (tc <= t1)
    axes[2].plot(t, dbg['integrated'][n0:n1], 'b-', lw=0.8, label='integration')
    axes[2].plot(tc[m], dbg['candidate_values'][m], 'k.', ms=4, label='candidates')
    axes[2].plot(tc[m], dbg['threshold1'][m], 'r--', lw=1, label='threshold1')
    axes[2].set_ylabel('integ'); axes[2].set_xlabel('time (s)'); axes[2].legend(loc='upper right'); axes[2].grid(alpha=.3)
    axes[0].set_title(f'record {rec}  {t0}-{t1} s')
    fig.tight_layout()
    p = os.path.join(out_dir, f'{rec}_{t0:.1f}_{t1:.1f}.png')
    fig.savefig(p, dpi=120)
    plt.close(fig)
    print(p)
