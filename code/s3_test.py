"""Dry heat waves against other days of the same place and month, with rain, wind, weekday and holidays. 95 % range: weeks of the calendar drawn again."""
import json, warnings, numpy as np, pandas as pd
warnings.filterwarnings('ignore'); rg = np.random.default_rng(1); YEARS = range(2018, 2026); P = pd.read_csv('data/places.csv').set_index('id')
gf = pd.to_datetime(['2018-03-30', '2019-04-19', '2020-04-10', '2021-04-02', '2022-04-15', '2023-04-07', '2024-03-29', '2025-04-18']); hol = set(pd.to_datetime([f'{y}-{d}' for y in YEARS for d in ('01-01', '04-21', '05-01', '09-07', '10-12', '11-02', '11-15', '12-25')] + ['2024-11-20', '2025-11-20'])).union(*(gf + pd.Timedelta(days=k) for k in (0, -45, -46, 62)))
T = pd.concat([pd.read_parquet(f'data/c{y}.parquet') for y in YEARS]).astype(float); T['no_storm_fire'] = T['all'] - T.weather - T.fire; R = []
for i in P.index:
    w = pd.DataFrame(json.load(open(f'data/weather/{i}.json'))['properties']['parameter']); w.index = pd.to_datetime(w.index); w = w.where(w > -90).astype(float); w.columns = ['tmax', 'tmin', 'rain', 'wind']
    w['rain_rt'] = np.sqrt(w.rain); w['rain_b'] = w.rain.shift(1); w['rain_a'] = w.rain.shift(-1)
    for q in (90, 95, 97.5, 99): h = w.tmax > w.loc['2018':'2026'].tmax.quantile(q / 100); k = h.groupby((~h).cumsum()).cumsum(); w[f'k{q}'] = k; w[f'wave{q}'] = (k >= 3) * 1.; w[f'hot{q}'] = ((k > 0) & (k < 3)) * 1.
    w['later'] = w.wave95.shift(-7); w = w['2018':'2025'].join(T.loc[i]); w[T.columns] = w[T.columns].fillna(0); w['id'] = i; R.append(w.dropna())
D = pd.concat(R).rename_axis('day').reset_index(); D['year'] = D.day.dt.year; D['week'] = (D.day - pd.Timestamp('2018-01-01')).dt.days // 7; D['cm'] = D.id.astype(str) + D.day.dt.strftime('%Y%m'); D['hol'] = D.day.isin(hol) * 1.; wd = D.day.dt.day_of_week
for k in range(1, 7): D[f'd{k}'] = (wd == k) * 1.
def effect(D, y, t, also=(), mult=100, B=300):
    X = [t, *also, 'rain', 'rain_rt', 'rain_b', 'wind', 'hol'] + [f'd{k}' for k in range(1, 7)]; m = D.groupby('cm')[y].transform('mean'); D, m = D[m > 0], m[m > 0]; X = [x for x in X if D[x].std() > 0]
    Z = (D[X] - D.groupby('cm')[X].transform('mean')).values; Y = (D[y] / m - 1).values; W = np.sqrt(m.values / m.mean()); u, iv = np.unique(D.week.values, return_inverse=True); o = np.argsort(iv, kind='stable'); b = np.searchsorted(iv[o], np.arange(len(u) + 1)); Z, Y, W = Z[o], Y[o], W[o]
    XX = np.array([(Z[a:c].T * W[a:c]) @ Z[a:c] for a, c in zip(b, b[1:])]); XY = np.array([(Z[a:c].T * W[a:c]) @ Y[a:c] for a, c in zip(b, b[1:])]); s = lambda i: (np.linalg.pinv(XX[i].sum(0), rcond=1e-10) @ XY[i].sum(0))[0] * mult
    v = (s(np.arange(len(u))), *np.percentile([s(rg.integers(0, len(u), len(u))) for _ in range(B)], [2.5, 97.5])); return v
rows = []
def show(name, v, n): rows.append((name, int(n), *np.round(v, 1))); print(f'{name}: {v[0]:+.1f}% [{v[1]:+.1f}; {v[2]:+.1f}]  n={int(n)}', flush=True)
S = D[(D.rain < 1) & (D.rain_b < 1) & (D.rain_a < 1)]; N = S[S.year >= 2021]; print(D.id.nunique(), 'places,', int(D['all'].sum()), 'unplanned outages 2018-2025')
show('Dry heat wave, 2021-2025', effect(N, 'all', 'wave95', ['hot95']), N.wave95.sum())
for y in YEARS: s = S[S.year == y]; show(f'  {y}', effect(s, 'all', 'wave95', ['hot95'], B=200), s.wave95.sum())
for q in (90, 97.5, 99): show(f'Above percentile {q}', effect(N, 'all', f'wave{q}', [f'hot{q}']), N[f'wave{q}'].sum())
show('First two hot days', effect(N, 'all', 'hot95', ['wave95']), N.hot95.sum())
for c in ('overload', 'material', 'weather', 'fire', 'trees', 'animals', 'no_storm_fire', 'planned'): show(f'Cause: {c}', effect(N, c, 'wave95', ['hot95']), N[c].sum())
show('5 degrees more, dry days', effect(N, 'all', 'tmax', mult=500), len(N)); show('Wave 7 days later', effect(N, 'all', 'later', ['wave95', 'hot95']), N.later.sum())
lat = N.id.map(P.lat)
for n, a, b in (('South', -40, -25), ('Southeast, south of 20 S', -25, -20), ('Southeast and Centre-West, 20 to 12 S', -20, -12), ('North and Northeast', -12, 10)): s = N[(lat > a) & (lat <= b)]; show(f'Region: {n} ({s.id.nunique()} places)', effect(s, 'all', 'wave95', ['hot95'], B=200), s.wave95.sum())
sig = N.id.map(P.company); l = sorted((effect(N[sig != g], 'all', 'wave95', ['hot95'], B=2)[0], g) for g in sig.unique()); print(f'leaving out one company at a time: {l[0][0]:+.1f}% to {l[-1][0]:+.1f}%')
N = N.assign(wd=N.day.dt.day_of_week); x = N[N.k95 >= 3].join(N[N.k95 == 0].groupby(['cm', 'wd'])['all'].mean().rename('ref'), on=['cm', 'wd']).dropna(subset=['ref']); w = x.groupby('week')[['all', 'ref']].sum().values; e = lambda v: 100 * (v[:, 0].sum() / v[:, 1].sum() - 1); show('Simple check, same place, month and weekday', (e(w), *np.percentile([e(w[rg.integers(0, len(w), len(w))]) for _ in range(3000)], [2.5, 97.5])), len(x))
pd.DataFrame(rows, columns='what n effect low high'.split()).assign(what=lambda d: d.what.str.strip()).to_csv('results/effects.csv', index=False)
