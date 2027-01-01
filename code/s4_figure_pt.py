import pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
t = pd.read_csv('results/effects.csv').set_index('what'); plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
A = [('10% dos dias mais quentes', 'Above percentile 90'), ('5% mais quentes', 'Dry heat wave, 2021-2025'), ('2,5% mais quentes', 'Above percentile 97.5'), ('1% mais quentes', 'Above percentile 99')]
B = [('Sobrecarga', 'Cause: overload'), ('Árvores', 'Cause: trees'), ('Equipamento ou material', 'Cause: material'), ('Animais', 'Cause: animals'), ('Obras programadas', 'Cause: planned')]
fig, ax = plt.subplots(1, 2, figsize=(10, 3.7)); fig.patch.set_facecolor('#fcfcfb')
for a, rows, title in ((ax[0], A, 'Quanto mais quente a onda, mais faltas de luz'), (ax[1], B, 'Por causa, 5% dos dias mais quentes')):
    a.set_facecolor('#fcfcfb'); a.axvline(0, color='#8a8983', lw=1)
    for i, (n, k) in enumerate(rows):
        r = t.loc[k]; a.plot([r.low, r.high], [-i, -i], color='#9dc3ee', lw=6, solid_capstyle='round', zorder=1); a.plot(r.effect, -i, 'o', color='#2a78d6', ms=9, mec='#fcfcfb', mew=2, zorder=2); a.text(r.effect, -i + .24, f'{r.effect + 0:+.0f}%'.replace('-0%', '0%').replace('+0%', '0%'), ha='center', color='#0b0b0b', fontsize=9.5)
    a.set_yticks([-i for i in range(len(rows))]); a.set_yticklabels([n for n, _ in rows], color='#0b0b0b'); a.set_ylim(-len(rows) + .5, .6); a.set_title(title, loc='left', fontsize=11, color='#0b0b0b'); a.grid(axis='x', color='#e8e7e3', lw=.8); a.set_axisbelow(True); a.tick_params(length=0, axis='both'); a.xaxis.set_major_formatter(lambda v, _: f'{v:+.0f}%' if v else '0%'); [s.set_visible(False) for s in a.spines.values()]; a.set_xlabel('Faltas não programadas a mais que em outros dias secos', color='#52514e')
ax[1].set_xlabel('Faltas a mais que em outros dias secos', color='#52514e'); fig.tight_layout(w_pad=3); fig.savefig('figures/heat_waves_pt.png', dpi=170, facecolor=fig.get_facecolor())
