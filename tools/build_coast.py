"""Natural Earth 10m kara ve küçük ada verisinden Marmara kıyı yolunu üretir.
Kullanım: python tools/build_coast.py ne_marmara.json > site/coast.txt
Projeksiyon site/index.html ile aynı olmalı."""
import json, math, sys
LON0, LON1, LAT1 = 26.55, 29.95, 41.22
KX = 111.2 * math.cos(math.radians(40.7))
K = 1000 / ((LON1 - LON0) * KX)
X = lambda lon: (lon - LON0) * KX * K
Y = lambda lat: (LAT1 - lat) * 111.2 * K
d = json.load(open(sys.argv[1]))
gs = d.get('geometries') or [f['geometry'] for f in d['features']]
out = []
for g in gs:
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for p in polys:
        for r in p:
            out.append('M' + 'L'.join(f"{X(x):.1f},{Y(y):.1f}" for x, y in r) + 'Z')
print(''.join(out))
