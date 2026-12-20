"""Tessere dei fondali per Shift (formato SHB1). Da un GeoTIFF EMODnet 1°x1° (float32, negativo in mare).
Uso: python fondali.py <tif> <lat0> <lon0> <uscita.shb.gz>"""
import sys, gzip, struct, numpy as np, tifffile
from skimage import measure

LIVELLI = [10, 20, 50, 100, 200, 500, 1000, 2000]
TOLL_M = 30.0

def quantizza(d):
    q = np.where(d < 200, np.round(d), np.where(d < 1000, np.round(d / 5) * 5, np.round(d / 25) * 25))
    return q

def tessera(tif, lat0, lon0, out):
    a = tifffile.imread(tif).astype(np.float64)
    n = a.shape[0]
    nod = ~np.isfinite(a) | (a < -20000) | (a > 20000)
    depth = -a  # positivo in mare
    sea = (~nod) & (depth > 0)
    if not sea.any():
        return None
    costiera = (sea & (depth < 200)).any()
    passo = 1 if costiera else 4
    d = np.where(sea, np.clip(depth, 1, 65534), 0)
    if passo > 1:
        m = n // passo
        dd = d[:m * passo, :m * passo].reshape(m, passo, m, passo)
        cnt = (dd > 0).sum(axis=(1, 3))
        s = dd.sum(axis=(1, 3))
        d = np.where(cnt * 2 >= passo * passo, s / np.maximum(cnt, 1), 0)
    g = np.where(d > 0, np.clip(quantizza(d), 1, 65534), 0).astype(np.uint16)
    rows = g.astype(np.int32)
    delta = np.diff(rows, axis=1, prepend=0).astype(np.int64) & 0xFFFF
    grid_bytes = delta.astype('>u2').tobytes()
    # isobate sulla griglia intera (terra = -1, nodata = -1)
    c = np.where(nod, np.nan, depth)
    c = np.where(np.isnan(c), -1.0, c)
    linee = []
    cella_m = 111320.0 / n
    for liv in LIVELLI:
        if not ((c > liv).any() and (c < liv).any()):
            continue
        ls = []
        for cont in measure.find_contours(c, liv):
            if len(cont) < 3: continue
            s = measure.approximate_polygon(cont, tolerance=TOLL_M / cella_m)
            if len(s) < 2: continue
            lat = lat0 + 1 - (s[:, 0] + 0.5) / n
            lon = lon0 + (s[:, 1] + 0.5) / n
            lung = np.hypot(np.diff(lat), np.diff(lon) * np.cos(np.radians(lat0 + .5))).sum() * 60
            if lung < 0.15 and len(s) < 6: continue  # scarti sotto ~300 m
            ls.append(np.stack([np.round(lat * 1e5), np.round(lon * 1e5)], 1).astype('>i4'))
        if ls: linee.append((liv, ls))
    b = bytearray()
    b += b'SHB1' + struct.pack('>hhHHi', lat0, lon0, g.shape[0], passo, 2024)
    b += grid_bytes
    b += struct.pack('>H', len(linee))
    for liv, ls in linee:
        b += struct.pack('>HI', liv, len(ls))
        for p in ls:
            b += struct.pack('>I', len(p)); b += p.tobytes()
    with gzip.open(out, 'wb', 9) as f: f.write(bytes(b))
    return dict(n=int(g.shape[0]), coastal=bool(costiera), lines=sum(len(l) for _, l in linee))

if __name__ == '__main__':
    print(tessera(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]))
