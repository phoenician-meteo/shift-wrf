#!/usr/bin/env python3
"""
Rilievi per Shift, a blocchi di 4 x 4 gradi da scaricare per area (come la carta nautica). 26/12/2026, Giano: "i rilievi
soltanto nella fascia dei 20 km non funzionano, sono orribili, mettiamo tutto quanto; però dovrebbero poter essere
scaricati per area come con la carta nautica".

Fonte: Copernicus DEM GLO-90 (90 m, riquadri di 1 grado dall'archivio pubblico su Amazon), la stessa del pacchetto
d'Europa di Shift, ridotta a 240 celle per grado (15", circa 460 m) facendo la media. Tutta la terra, nessun taglio.

Ogni blocco è un pacchetto RGR2 (lo stesso formato dei rilievi dentro Shift) con tre livelli: la griglia fine, poi
ridotta di 4 e di 16, in riquadri di 240 celle. Nome: r_<S|N>lat<E|W>lon.rgr con l'angolo sud-ovest (multipli di 4).
Un blocco tutto mare non si scrive. Accanto, un pezzo d'indice rilievi_<area>.json:
  {"fonte": ..., "blocchi": {"S36E148": {"s":-36,"n":-32,"w":148,"e":152,"byte":123}, ...}}

Uso: rilievi.py <cartella> <sud> <nord> <ovest> <est> <area>
"""
import io, json, math, os, struct, sys, zlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import requests

FINE = 240          # celle per grado
BLOCK = 4           # gradi per lato di un blocco
FONTE = "Copernicus DEM GLO-90 (© DLR e Airbus, distribuito da ESA/Copernicus), ridotto a 15\""


def encode(elev):
    """Quota in metri -> intero a 16 bit. Il mare (quota <= 0 o non definita) vale 0, la terra almeno 1."""
    e = np.nan_to_num(elev, nan=-1.0)
    return np.where(e > 0.0, np.clip(np.rint(e), 1, 9000), 0).astype(np.uint16)


def pack_tile(block):
    """Differenze lungo la riga, poi piano dei byte bassi seguito da quello dei byte alti, poi deflate."""
    d = np.diff(block.astype(np.int32), axis=1, prepend=0) & 0xFFFF
    return zlib.compress((d & 0xFF).astype(np.uint8).tobytes() + (d >> 8).astype(np.uint8).tobytes(), 9)


def block_mean(a, f):
    r, c = a.shape
    return a[: r // f * f, : c // f * f].reshape(r // f, f, c // f, f).mean(axis=(1, 3))


def write_pack(path, levels):
    """levels: lista di (lat sud, lon ovest, passo, griglia con righe da sud a nord, celle per riquadro)."""
    header = io.BytesIO(); data = io.BytesIO()
    header.write(b"RGR2"); header.write(struct.pack(">i", len(levels)))
    tables = []
    for lat0, lon0, cell, grid, tile in levels:
        codes = encode(grid) if grid.dtype != np.uint16 else grid
        rows, cols = codes.shape
        ty, tx = math.ceil(rows / tile), math.ceil(cols / tile)
        index = []
        for j in range(ty):
            for i in range(tx):
                b = np.zeros((tile, tile), dtype=np.uint16)
                part = codes[j * tile:(j + 1) * tile, i * tile:(i + 1) * tile]
                b[: part.shape[0], : part.shape[1]] = part
                if b.any():
                    blob = pack_tile(b); index.append((data.tell(), len(blob))); data.write(blob)
                else:
                    index.append((0, 0))
        tables.append((lat0, lon0, cell, rows, cols, tile, ty, tx, index))
    for lat0, lon0, cell, rows, cols, tile, ty, tx, index in tables:
        header.write(struct.pack(">dddiiiii", lat0, lon0, cell, rows, cols, tile, ty, tx))
        for off, ln in index:
            header.write(struct.pack(">ii", off, ln))
    with open(path, "wb") as f:
        f.write(header.getvalue()); f.write(data.getvalue())


def tile_url(lat, lon):
    name = f"Copernicus_DSM_COG_30_{'N' if lat >= 0 else 'S'}{abs(lat):02d}_00_{'E' if lon >= 0 else 'W'}{abs(lon):03d}_00_DEM"
    return f"https://copernicus-dem-90m.s3.amazonaws.com/{name}/{name}.tif"


session = requests.Session()


def one_degree(lat, lon):
    """Il grado (angolo sud-ovest lat, lon) a FINE x FINE celle, righe da sud a nord; None se è tutto mare."""
    import rasterio
    err = ""
    for _ in range(4):
        try:
            r = session.get(tile_url(lat, lon), timeout=120)
            if r.status_code in (403, 404):
                return None
            r.raise_for_status()
            with rasterio.MemoryFile(r.content) as mem, mem.open() as src:
                a = src.read(1).astype(np.float32)
            h, w = a.shape
            rep = FINE // math.gcd(w, FINE)
            if rep > 1:
                a = np.repeat(a, rep, axis=1); w *= rep
            fy, fx = h // FINE, w // FINE
            small = a[: fy * FINE, : fx * FINE].reshape(FINE, fy, FINE, fx).mean(axis=(1, 3))
            return small[::-1, :]
        except Exception as e:  # noqa: BLE001
            err = str(e)
    raise RuntimeError(f"{lat:+03d} {lon:+04d}: {err}")


def name_of(lat, lon):
    return f"{'S' if lat < 0 else 'N'}{abs(lat):02d}{'W' if lon < 0 else 'E'}{abs(lon):03d}"


def main():
    out, s, n, w, e, area = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
    os.makedirs(out, exist_ok=True)
    b0 = lambda x: int(math.floor(x / BLOCK) * BLOCK)
    blocks = [(la, lo) for la in range(b0(s), int(math.ceil(n)), BLOCK) for lo in range(b0(w), int(math.ceil(e)), BLOCK)]
    print(f"blocchi da provare: {len(blocks)}", flush=True)
    index = {}
    total = 0
    with ThreadPoolExecutor(12) as pool:
        for la, lo in blocks:
            degs = [(la + j, lo + i) for j in range(BLOCK) for i in range(BLOCK)]
            parts = list(pool.map(lambda d: one_degree(*d), degs))
            if all(p is None for p in parts):
                continue
            grid = np.zeros((BLOCK * FINE, BLOCK * FINE), dtype=np.float32)
            for (dla, dlo), p in zip(degs, parts):
                if p is not None:
                    j, i = dla - la, dlo - lo
                    grid[j * FINE:(j + 1) * FINE, i * FINE:(i + 1) * FINE] = p
            codes = encode(grid)
            if not codes.any():
                continue
            cell = 1.0 / FINE
            g4 = block_mean(codes.astype(np.float32), 4)
            levels = [(float(la), float(lo), cell, codes, FINE), (float(la), float(lo), cell * 4, g4, FINE), (float(la), float(lo), cell * 16, block_mean(g4, 4), FINE)]
            nm = name_of(la, lo)
            path = os.path.join(out, f"r_{nm}.rgr")
            write_pack(path, levels)
            size = os.path.getsize(path); total += size
            index[nm] = {"s": la, "n": la + BLOCK, "w": lo, "e": lo + BLOCK, "byte": size}
            print(f"  {nm}: terra {100.0 * np.count_nonzero(codes) / codes.size:.0f}%, quota massima {int(codes.max())} m, {size / 1e6:.2f} MB", flush=True)
    with open(os.path.join(out, f"rilievi_{area}.json"), "w") as f:
        json.dump({"fonte": FONTE, "blocchi": index}, f)
    print(f"area {area}: {len(index)} blocchi con terra, {total / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
