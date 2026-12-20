"""Tutte le tessere 1°x1° dei fondali del Mediterraneo da EMODnet (DTM, emodnet__mean), per Shift.
Uscita: f_<TESSERA>.shb.gz, fondali.json (indice), mare_1min.npz (maschera del mare a 1').
Uso: python fondali_tutte.py <cartella> [sud nord ovest est]"""
import sys, os, json, time, datetime, concurrent.futures as cf, urllib.request
import numpy as np, tifffile
sys.path.insert(0, os.path.dirname(__file__))
from fondali import tessera

WCS = ("https://ows.emodnet-bathymetry.eu/wcs?service=WCS&version=2.0.1&request=GetCoverage"
       "&CoverageId=emodnet__mean&format=image/tiff&subset=Lat({s},{n})&subset=Long({w},{e})")
S, N, W, E = 30, 46, -6, 37

def nome(lat, lon):
    return f"{'N' if lat >= 0 else 'S'}{abs(lat):02d}{'E' if lon >= 0 else 'W'}{abs(lon):03d}"

def candidata(lat, lon):
    if lat >= 43 and lon < 0: return False          # golfo di Biscaglia
    if lat >= 42 and lon >= 27: return False        # Mar Nero
    if lat >= 41 and lon >= 30: return False
    return True

def scarica(lat, lon, tmp):
    p = os.path.join(tmp, nome(lat, lon) + '.tif')
    for prova in range(4):
        try:
            u = WCS.format(s=lat, n=lat + 1, w=lon, e=lon + 1)
            with urllib.request.urlopen(u, timeout=120) as r: b = r.read()
            if b[:2] in (b'II', b'MM'):
                open(p, 'wb').write(b); return p
        except Exception as ex:
            print('  riprovo', nome(lat, lon), ex)
        time.sleep(5 * (prova + 1))
    return None

def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    s, n, w, e = (S, N, W, E) if len(sys.argv) < 6 else map(int, sys.argv[2:6])
    tmp = os.path.join(out, '_tif'); os.makedirs(tmp, exist_ok=True)
    celle = [(la, lo) for la in range(s, n) for lo in range(w, e) if candidata(la, lo)]
    mask = np.zeros(((N - S) * 60, (E - W) * 60), bool)
    indice = {}
    def lavora(c):
        la, lo = c
        p = scarica(la, lo, tmp)
        if not p: return c, None, None
        a = tifffile.imread(p).astype(np.float64)
        info = tessera(p, la, lo, os.path.join(out, f'f_{nome(la, lo)}.shb.gz'))
        os.remove(p)
        k = a.shape[0] // 60
        sea = (a < 0) & (a > -20000)
        m = sea[:k * 60, :k * 60].reshape(60, k, 60, k).any(axis=(1, 3))
        return c, info, m
    with cf.ThreadPoolExecutor(4) as ex:
        for i, (c, info, m) in enumerate(ex.map(lavora, celle)):
            la, lo = c
            if m is not None:
                r0 = (N - la - 1) * 60; c0 = (lo - W) * 60
                mask[r0:r0 + 60, c0:c0 + 60] = m
            if info:
                f = os.path.join(out, f'f_{nome(la, lo)}.shb.gz')
                indice[nome(la, lo)] = [os.path.getsize(f), info['n']]
            if i % 25 == 0: print(i, '/', len(celle), nome(la, lo), info, flush=True)
    np.savez_compressed(os.path.join(out, 'mare_1min.npz'), mask=mask, s=S, n=N, w=W, e=E)
    json.dump({'v': 1, 'source': 'EMODnet Bathymetry DTM 2024 (emodnet__mean), CC BY 4.0',
               'made': datetime.date.today().isoformat(), 'tiles': indice},
              open(os.path.join(out, 'fondali.json'), 'w'), separators=(',', ':'))
    os.rmdir(tmp)
    tot = sum(v[0] for v in indice.values())
    print(f'{len(indice)} tessere, {tot/1e6:.1f} MB')

if __name__ == '__main__':
    main()
