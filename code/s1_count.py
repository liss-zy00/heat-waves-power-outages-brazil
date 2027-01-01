"""ANEEL outage files -> unplanned and planned outages for each network area, day and cause. usage: s1_count.py YEAR [folder with YEAR.parquet]"""
import sys, unicodedata, pandas as pd, pyarrow.parquet as pq
y = int(sys.argv[1]); D = sys.argv[2] if len(sys.argv) > 2 else 'data/'; ids = set(pd.read_csv('data/places.csv').id)
GROUPS = {'overload': 'SOBRECARGA', 'material': 'FALHA DE MATERIAL|SOBRECARGA|CORROSAO|SUBTENSAO|SOBRETENSAO', 'weather': 'DESCARGA|VENTO|INUNDACAO|EROSAO|CHUVA|GRANIZO|TEMPORAL', 'fire': 'QUEIMADA|INCENDIO', 'trees': 'ARVORE|VEGETACAO', 'animals': 'ANIMA'}
clean = lambda s: unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper().replace(';', '/').replace(' - ', '/').split('/')[-1].strip(); memo = {}; S = []
for b in pq.ParquetFile(f'{D}{y}.parquet').iter_batches(columns=['IdeConjuntoUnidadeConsumidora', 'DscTipoInterrupcao', 'DatInicioInterrupcao', 'DscFatoGeradorInterrupcao'], batch_size=1000000):
    d = b.to_pandas(); d.columns = ['id', 'kind', 'start', 'cause']; d = d[d.id.isin(ids)]; d['day'] = pd.to_datetime(d.start).dt.normalize(); d = d[d.day.dt.year == y]
    u = d.kind.str.startswith('N', na=False); d['planned'] = ~u; d['all'] = u; c = d.cause.fillna(''); c = c.map({k: memo.setdefault(k, clean(k)) for k in c.unique()})
    for k, r in GROUPS.items(): d[k] = u & c.str.contains(r)
    S.append(d.groupby(['id', 'day'])[['all', 'planned', *GROUPS]].sum())
T = pd.concat(S).groupby(level=[0, 1]).sum()
if y == 2025:  # in this file every line is there twice
    assert (T % 2 == 0).all().all(); T //= 2
T.to_parquet(f'data/c{y}.parquet'); print(y, T.sum().to_dict())
