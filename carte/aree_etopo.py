"""Fondali, maschera del mare e rilievo di un'area fuori dal Mediterraneo, da ETOPO 2022 a 15" (NOAA NCEI, pubblico dominio),
per Map → Nautical chart di Shift. EMODnet copre solo l'Europa: qui la stessa tessera SHB1 (carte/fondali.py) da ETOPO.

Uscita nella cartella:
  f_<TESSERA>.shb.gz           le tessere dei fondali con del mare (240 x 240 punti per grado, circa 460 m)
  fondali_<area>.json          il pezzo d'indice, nello stesso formato di fondali.json
  mare_1min_<area>.npz         la maschera del mare a 1' (per carte/segni.py)
  rilievo_<area>.npz           le quote della terra a 15" in interi (righe da sud a nord), per il rilievo di Shift

Uso: python aree_etopo.py <cartella> <sud> <nord> <ovest> <est> <area> [massimo di tessere dei fondali]
(gradi interi, sud e ovest compresi). Su un'area grande (26/12, "tutta l'Australia") prima si guarda l'area intera a 1'
(un punto ogni 4) e si tengono solo i gradi che servono:
  - fondali: i gradi con del mare e, nello stesso grado o in uno vicino, della terra, oppure fondali sotto i 200 m
    (secche, scogliere, piattaforma); se sono più del massimo, prima quelli con terra, poi le secche, poi gli altri;
  - rilievo: la fascia costiera, cioè la terra entro 20 km dal mare (Giano 26/12: "basta una fascia costiera, diciamo
    di venti chilometri"); l'interno resta vuoto e non pesa.
Il mare è quello collegato all'oceano: i laghi sotto il livello del mare (il lago Eyre) non contano.
Una release di GitHub tiene al più 1.000 file: il massimo lo passa il flusso, contando quelli che ci sono già.
Richiesta di Giano del 26/12/2026 (carta nautica e rilievi della Sydney Hobart, poi tutta l'Australia)."""
import sys, os, io, json, time, datetime, tempfile, urllib.request, urllib.parse, concurrent.futures as cf
import numpy as np, tifffile
from scipy.io import netcdf_file
from scipy import ndimage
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


def panoramica(s, n, w, e):
    """L'area intera a 1' (un punto ogni 4 dei 15"), a fasce di 4 gradi: matrice con righe da nord a sud."""
    fasce = []
    for top in range(n, s, -4):
        bot = max(s, top - 4)
        q = "[(%.4f):4:(%.4f)][(%.4f):4:(%.4f)]" % (bot + 0.001, top - 0.001, w + 0.001, e - 0.001)
        url = ERDDAP + "?z" + urllib.parse.quote(q, safe="():")
        for prova in range(5):
            try:
                with urllib.request.urlopen(url, timeout=300) as r:
                    b = r.read()
                f = netcdf_file(io.BytesIO(b), "r", mmap=False)
                z = np.array(f.variables["z"].data, dtype=np.float32)
                la = np.array(f.variables["latitude"].data)
                f.close()
                z = z.reshape(len(la), -1)
                if la[0] < la[-1]:
                    z = z[::-1, :]
                if z.shape != ((top - bot) * 60, (e - w) * 60):
                    raise ValueError(f"forma {z.shape}")
                fasce.append(z); break
            except Exception as ex:  # noqa: BLE001
                if prova == 4:
                    raise
                print("  riprovo la panoramica", top, ex, flush=True); time.sleep(15 * (prova + 1))
    return np.concatenate(fasce, axis=0)


FASCIA_KM = 20.0   # larghezza della fascia costiera del rilievo


def oceano(pan):
    """Il mare collegato al bordo dell'area (l'oceano), a 1': i laghi sotto il livello del mare restano fuori."""
    lab, _ = ndimage.label(pan < 0)
    bordo = np.unique(np.concatenate([lab[0, :], lab[-1, :], lab[:, 0], lab[:, -1]]))
    return np.isin(lab, bordo[bordo > 0])


def fascia_costiera(mare, s, n, w, e, km):
    """Vero per il mare e per la terra entro km dal mare, a 1'. A fasce di 2 gradi, con il passo in longitudine della fascia."""
    ny = mare.shape[0]
    out = np.zeros_like(mare)
    m = int(km / 1.852) + 2
    for top in range(0, ny, 120):
        a, b = max(0, top - m), min(ny, top + 120 + m)
        lat = n - (top + 60) / 60.0
        d = ndimage.distance_transform_edt(~mare[a:b], sampling=(1.852, 1.852 * np.cos(np.radians(lat))))
        out[top:min(ny, top + 120)] = (d <= km)[top - a:top - a + min(120, ny - top)]
    return out


def scegli(pan, s, n, w, e, massimo):
    """I gradi dei fondali e del rilievo, dalla panoramica."""
    ny, nx = n - s, e - w
    g = pan.reshape(ny, 60, nx, 60)
    oc = OCEANO.reshape(ny, 60, nx, 60)
    terra = (g > 0).any(axis=(1, 3)); mare = oc.any(axis=(1, 3))
    secca = (oc & (g > -200)).any(axis=(1, 3))
    def vicini(m):
        v = m.copy()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                sh = np.zeros_like(m)
                ys, yd = (slice(max(dy, 0), ny + min(dy, 0)), slice(max(-dy, 0), ny + min(-dy, 0)))
                xs, xd = (slice(max(dx, 0), nx + min(dx, 0)), slice(max(-dx, 0), nx + min(-dx, 0)))
                sh[yd, xd] = m[ys, xs]
                v |= sh
        return v
    vt, vm = vicini(terra), vicini(mare)
    def grado(i, j): return (n - 1 - i, w + j)       # riga i da nord, colonna j da ovest -> (lat0, lon0)
    prima, dopo, poi = [], [], []
    for i in range(ny):
        for j in range(nx):
            if not mare[i, j]: continue
            if terra[i, j]: prima.append(grado(i, j))
            elif secca[i, j]: dopo.append(grado(i, j))
            elif vt[i, j]: poi.append(grado(i, j))
    fondali = (prima + dopo + poi)[:massimo]
    rilievo = [grado(i, j) for i in range(ny) for j in range(nx) if terra[i, j] and vm[i, j]]
    print(f"gradi: {int(mare.sum())} con mare, {int(terra.sum())} con terra; fondali {len(prima)} costieri + {len(dopo)} secche + "
          f"{len(poi)} vicini alla costa = {len(prima) + len(dopo) + len(poi)}, tenuti {len(fondali)} (massimo {massimo}); "
          f"rilievo {len(rilievo)} gradi della fascia costiera", flush=True)
    return set(fondali), set(rilievo)


def main():
    out = sys.argv[1]
    s, n, w, e = map(int, sys.argv[2:6])
    area = sys.argv[6]
    massimo = int(sys.argv[7]) if len(sys.argv) > 7 else 10 ** 6
    os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp(dir=out)
    global OCEANO
    pan = panoramica(s, n, w, e)
    OCEANO = oceano(pan)
    costa = fascia_costiera(OCEANO, s, n, w, e, FASCIA_KM)
    per_fondali, per_rilievo = scegli(pan, s, n, w, e, massimo)
    celle = sorted(per_fondali | per_rilievo, key=lambda c: (-c[0], c[1]))
    mask = OCEANO.copy()                                          # righe da nord a sud, come mare_1min.npz
    rilievo = np.zeros(((n - s) * P, (e - w) * P), np.uint16)     # righe da sud a nord, come tools/build_relief.py
    indice = {}
    falliti = []

    def lavora(c):
        la, lo = c
        try:
            z = scarica(la, lo)
        except Exception as ex:  # noqa: BLE001
            return c, None, str(ex)
        info = None
        if c in per_fondali:
            p = os.path.join(tmp, nome(la, lo) + ".tif")
            tifffile.imwrite(p, z.astype(np.float32))
            info = tessera(p, la, lo, os.path.join(out, f"f_{nome(la, lo)}.shb.gz"))
            os.remove(p)
        return c, (z, info), None

    print(f"gradi da scaricare a 15\": {len(celle)}", flush=True)
    with cf.ThreadPoolExecutor(4) as ex:
        for i, (c, res, err) in enumerate(ex.map(lavora, celle)):
            la, lo = c
            if res is None:
                falliti.append(err); print("  FALLITO", err, flush=True); continue
            z, info = res
            r0 = (n - la - 1) * 60; c0 = (lo - w) * 60
            sea = np.isfinite(z) & (z < 0) & np.repeat(np.repeat(OCEANO[r0:r0 + 60, c0:c0 + 60], 4, 0), 4, 1)
            mask[r0:r0 + 60, c0:c0 + 60] |= sea.reshape(60, 4, 60, 4).any(axis=(1, 3))
            if c in per_rilievo:
                vicino = np.repeat(np.repeat(costa[r0:r0 + 60, c0:c0 + 60], 4, 0), 4, 1)
                land = np.where(vicino & np.isfinite(z) & (z > 0), np.clip(np.rint(z), 1, 9000), 0).astype(np.uint16)
                j = la - s; k = lo - w
                rilievo[j * P:(j + 1) * P, k * P:(k + 1) * P] = land[::-1, :]
            if info:
                f = os.path.join(out, f"f_{nome(la, lo)}.shb.gz")
                indice[nome(la, lo)] = [os.path.getsize(f), info["n"]]
            if i % 50 == 0:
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
