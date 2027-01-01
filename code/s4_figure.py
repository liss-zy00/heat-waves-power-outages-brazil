import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
t = pd.read_csv('results/effects.csv').set_index('what'); plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
A = [('Hottest 10% of days', 'Above percentile 90'), ('Hottest 5%', 'Dry heat wave, 2021-2025'), ('Hottest 2.5%', 'Above percentile 97.5'), ('Hottest 1%', 'Above percentile 99')]
B = [('Overload', 'Cause: overload'), ('Trees', 'Cause: trees'), ('Equipment or material', 'Cause: material'), ('Animals', 'Cause: animals'), ('Planned works', 'Cause: planned')]
fig, ax = plt.subplots(1, 2, figsize=(10, 3.7)); fig.patch.set_facecolor('#fcfcfb')
for a, rows, title in ((ax[0], A, 'The hotter the wave, the more outages'), (ax[1], B, 'By cause, hottest 5% of days')):
    a.set_facecolor('#fcfcfb'); a.axvline(0, color='#8a8983', lw=1)
    for i, (n, k) in enumerate(rows):
        r = t.loc[k]; a.plot([r.low, r.high], [-i, -i], color='#9dc3ee', lw=6, solid_capstyle='round', zorder=1); a.plot(r.effect, -i, 'o', color='#2a78d6', ms=9, mec='#fcfcfb', mew=2, zorder=2); a.text(r.effect, -i + .24, f'{r.effect + 0:+.0f}%'.replace('-0%', '0%').replace('+0%', '0%'), ha='center', color='#0b0b0b', fontsize=9.5)
    a.set_yticks([-i for i in range(len(rows))]); a.set_yticklabels([n for n, _ in rows], color='#0b0b0b'); a.set_ylim(-len(rows) + .5, .6); a.set_title(title, loc='left', fontsize=11, color='#0b0b0b'); a.grid(axis='x', color='#e8e7e3', lw=.8); a.set_axisbelow(True); a.tick_params(length=0, axis='both'); a.xaxis.set_major_formatter(lambda v, _: f'{v:+.0f}%' if v else '0%'); [s.set_visible(False) for s in a.spines.values()]; a.set_xlabel('More unplanned outages than on other dry days', color='#52514e')
ax[1].set_xlabel('More outages than on other dry days', color='#52514e'); fig.tight_layout(w_pad=3); fig.savefig('figures/heat_waves.png', dpi=170, facecolor=fig.get_facecolor())
