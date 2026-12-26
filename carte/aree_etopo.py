"""Fondali, maschera del mare e rilievo di un'area fuori dal Mediterraneo, da ETOPO 2022 a 15" (NOAA NCEI, pubblico dominio),
per Map → Nautical chart di Shift. EMODnet copre solo l'Europa: qui la stessa tessera SHB1 (carte/fondali.py) da ETOPO.

Uscita nella cartella:
  f_<TESSERA>.shb.gz           le tessere dei fondali con del mare (240 x 240 punti per grado, circa 460 m)
  fondali_<area>.json          il pezzo d'indice, nello stesso formato di fondali.json
  mare_1min_<area>.npz         la maschera del mare a 1' (per carte/segni.py)
  rilievo_<area>.npz           le quote della terra a 15" in interi (righe da sud a nord), per il rilievo di Shift

Uso: python aree_etopo.py <cartella> <sud> <nord> <ovest> <est> <area>     (gradi interi, sud e ovest compresi)
Richiesta di Giano del 26/12/2026 (carta nautica e rilievi della Sydney Hobart)."""
import sys, os, io, json, time, datetime, tempfile, urllib.request, urllib.parse, concurrent.futures as cf
import numpy as np, tifffile
from scipy.io import netcdf_file
sys.path.insert(0, os.path.dirname(__file__))
from fondali import tessera

ERDDAP = "https://coastwatch.pfeg.noaa.gov/erddap/griddap/ETOPO_2022_v1_15s.nc"
P = 240  # punti per grado a 15"


def nome(lat, lon):
    return f"{'N' if lat >= 0 else 'S'}{abs(lat):02d}{'E' if lon >= 0 else 'W'}{abs(lon):03d}"


def scarica(lat, lon):
    """Il grado (lat, lon)-(lat+1, lon+1): 240 x 240 quote in metri, righe da nord a sud."""
    # i centri delle celle stanno a 7,5" dai bordi: chiedendo lat0+0,001 … lat0+0,999 escono esattamente 240 righe
    q = "[(%.4f):1:(%.4f)][(%.4f):1:(%.4f)]" % (lat + 0.001, lat + 0.999, lon + 0.001, lon + 0.999)
    url = ERDDAP + "?z" + urllib.parse.quote(q, safe="():")
    err = None
    for prova in range(5):
        try:
            with urllib.request.urlopen(url, timeout=180) as r:
                b = r.read()
            f = netcdf_file(io.BytesIO(b), "r", mmap=False)
            z = np.array(f.variables["z"].data, dtype=np.float64)
            la = np.array(f.variables["latitude"].data, dtype=np.float64)
            f.close()
            z = z.reshape(len(la), -1)
            if la[0] < la[-1]:
                z = z[::-1, :]
            if z.shape != (P, P):
                raise ValueError(f"forma {z.shape}")
            return z
        except Exception as ex:  # noqa: BLE001
            err = ex
            time.sleep(10 * (prova + 1))
    raise RuntimeError(f"{nome(lat, lon)}: {err}")


def main():
    out = sys.argv[1]
    s, n, w, e = map(int, sys.argv[2:6])
    area = sys.argv[6]
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(dir=out)
    celle = [(la, lo) for la in range(s, n) for lo in range(w, e)]
    mask = np.zeros(((n - s) * 60, (e - w) * 60), bool)          # righe da nord a sud, come mare_1min.npz
    rilievo = np.zeros(((n - s) * P, (e - w) * P), np.uint16)     # righe da sud a nord, come tools/build_relief.py
    indice = {}
    falliti = []

    def lavora(c):
        la, lo = c
        try:
            z = scarica(la, lo)
        except Exception as ex:  # noqa: BLE001
            return c, None, str(ex)
        p = os.path.join(tmp, nome(la, lo) + ".tif")
        tifffile.imwrite(p, z.astype(np.float32))
        info = tessera(p, la, lo, os.path.join(out, f"f_{nome(la, lo)}.shb.gz"))
        os.remove(p)
        return c, (z, info), None

    with cf.ThreadPoolExecutor(3) as ex:
        for i, (c, res, err) in enumerate(ex.map(lavora, celle)):
            la, lo = c
            if res is None:
                falliti.append(err); print("  FALLITO", err, flush=True); continue
            z, info = res
            sea = np.isfinite(z) & (z < 0)
            r0 = (n - la - 1) * 60; c0 = (lo - w) * 60
            mask[r0:r0 + 60, c0:c0 + 60] = sea.reshape(60, 4, 60, 4).any(axis=(1, 3))
            land = np.where(np.isfinite(z) & (z > 0), np.clip(np.rint(z), 1, 9000), 0).astype(np.uint16)
            j = la - s; k = lo - w
            rilievo[j * P:(j + 1) * P, k * P:(k + 1) * P] = land[::-1, :]
            if info:
                f = os.path.join(out, f"f_{nome(la, lo)}.shb.gz")
                indice[nome(la, lo)] = [os.path.getsize(f), info["n"]]
            if i % 20 == 0:
                print(i, "/", len(celle), nome(la, lo), info, flush=True)
    os.rmdir(tmp)
    if falliti:
        sys.exit(f"{len(falliti)} gradi non scaricati: riprova")
    np.savez_compressed(os.path.join(out, f"mare_1min_{area}.npz"), mask=mask, s=s, n=n, w=w, e=e)
    np.savez_compressed(os.path.join(out, f"rilievo_{area}.npz"), quote=rilievo, s=s, n=n, w=w, e=e, celle_per_grado=P)
    json.dump({"v": 1, "source": 'ETOPO 2022 15" (NOAA NCEI), pubblico dominio', "made": datetime.date.today().isoformat(),
               "tiles": indice}, open(os.path.join(out, f"fondali_{area}.json"), "w"), separators=(",", ":"))
    tot = sum(v[0] for v in indice.values())
    print(f"{len(indice)} tessere dei fondali, {tot / 1e6:.1f} MB; terra: {int((rilievo > 0).sum())} celle, quota massima {int(rilievo.max())} m")


if __name__ == "__main__":
    main()
