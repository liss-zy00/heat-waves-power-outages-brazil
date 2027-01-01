"""Daily weather at each place from NASA POWER, 2018 to 2025."""
import json, os, time, urllib.request as u, concurrent.futures as F, pandas as pd
os.makedirs('data/weather', exist_ok=True)
def get(r):
    f = f'data/weather/{r.id}.json'
    for _ in range(8):
        if os.path.exists(f): return
        try: d = u.urlopen(f'https://power.larc.nasa.gov/api/temporal/daily/point?parameters=T2M_MAX,T2M_MIN,PRECTOTCORR,WS10M_MAX&community=RE&longitude={r.lon:.3f}&latitude={r.lat:.3f}&start=20171220&end=20261231&format=JSON', timeout=90).read(); json.loads(d); open(f, 'wb').write(d)
        except Exception: time.sleep(5)
with F.ThreadPoolExecutor(4) as ex: list(ex.map(get, pd.read_csv('data/places.csv').itertuples()))
print(len(os.listdir('data/weather')), 'places')
