"""WRF a 1,5 km degli open data di MeteoHub (Agenzia ItaliaMeteo) ritagliati per il routing di Shift.

Giano 20/12: "a me piacerebbe poter scaricare quel grib per i routing". Due insiemi:
  WRF_OL  Fondazione CIMA, 1,5 km, Mercatore, 48 ore, corsa delle 00 (licenza CC BY-SA 4.0, attribuzione CIMA)
  WRF     catena ItaliaMeteo-CIMA-LaMMA, 1,5 km, Lambert, 72 ore, corse 00 e 12, negli open data a singhiozzo
          (licenza CC BY 4.0, attribuzione Agenzia ItaliaMeteo - consorzio WRF CIMA-LaMMA)
Licenze lette il 20/12 da /api/datasets?licenceSpecs=true. I ritagli restano sotto CC BY-SA 4.0 (WRF_OL) e CC BY 4.0
(WRF), con l'attribuzione nel file LEGGIMI della release `italiameteo`.

Uscita: per ogni zona un GRIB2 su griglia lat/lon regolare a 0,015°, ogni ora, con vento a 10 m (0/2/2, 0/2/3),
pressione al livello del mare (0/3/1) e temperatura a 2 m (0/0/0), come i GRIB di Phoenician (stessa scrittura,
wrf_grib.messaggio). Niente raffiche: questi pacchetti non le hanno. Vento riportato a nord vero.

Uso: italiameteo_wrf.py INSIEME FILE.grib CARTELLA_USCITA
"""
import os
import sys
from datetime import datetime, timedelta, timezone

import eccodes as ec
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from wrf_grib import CAMPI, messaggio  # noqa: E402

PASSO = 15000  # micro-gradi (0,015°)
# zone (sud, nord, ovest, est). Giano 20/12: Sicilia e Tirreno sud; Tirreno-Ligure per la Palermo-Montecarlo.
ZONE = {
    "sicilia-tirreno": (36.0, 40.5, 10.0, 16.5),
    "tirreno-ligure": (40.0, 44.4, 6.8, 12.6),
}
VOLUTI = {"10u": "u10", "10v": "v10", "prmsl": "prmsl", "2t": "t2m"}
CAMPO = {c[0]: c for c in CAMPI}


def griglia_zona(z):
    s, n, w, e = ZONE[z]
    lats = np.arange(int(n * 1e6), int(s * 1e6) - 1, -PASSO)
    lons = np.arange(int(w * 1e6), int(e * 1e6) + 1, PASSO)
    return lats, lons


class Sorgente:
    """Dalla griglia del modello (Mercatore o Lambert) ai punti lat/lon: indici frazionari e rotazione del vento."""

    def __init__(self, h):
        self.tipo = ec.codes_get(h, "gridType")
        self.scansione = (ec.codes_get(h, "iScansNegatively"), ec.codes_get(h, "jScansPositively"))
        self.nx, self.ny = ec.codes_get(h, "Nx"), ec.codes_get(h, "Ny")
        self.rel = ec.codes_get(h, "uvRelativeToGrid") if self.tipo != "mercator" else 0
        la = ec.codes_get_array(h, "latitudes").reshape(self.ny, self.nx)
        lo = ec.codes_get_array(h, "longitudes").reshape(self.ny, self.nx)
        lo = np.where(lo > 180, lo - 360, lo)
        self.la, self.lo = la, lo
        if self.tipo == "lambert":
            from pyproj import Proj
            r = ec.codes_get(h, "radius") if ec.codes_is_defined(h, "radius") else 6371229.0
            self.p = Proj(proj="lcc", lat_1=ec.codes_get(h, "Latin1InDegrees"), lat_2=ec.codes_get(h, "Latin2InDegrees"),
                          lat_0=ec.codes_get(h, "LaDInDegrees"), lon_0=ec.codes_get(h, "LoVInDegrees"), R=r)
            x0, y0 = self.p(lo[0, 0], la[0, 0])
            x1, y1 = self.p(lo[-1, -1], la[-1, -1])
            self.x0, self.y0 = x0, y0
            self.dx = (x1 - x0) / (self.nx - 1)
            self.dy = (y1 - y0) / (self.ny - 1)

    def pesi(self, lats_u, lons_u):
        LA, LO = np.meshgrid(lats_u / 1e6, lons_u / 1e6, indexing="ij")
        if self.tipo == "mercator":
            col = self.la[:, 0]
            riga = self.lo[0, :]
            oj = np.argsort(col)
            fj = np.interp(LA, col[oj], oj.astype(float))
            fi = np.interp(LO, riga, np.arange(self.nx, dtype=float))
            seno = coseno = None
        else:
            x, y = self.p(LO, LA)
            fi = (x - self.x0) / self.dx
            fj = (y - self.y0) / self.dy
            # direzione del nord vero nella griglia del modello, punto per punto
            xn, yn = self.p(LO, LA + 0.01)
            th = np.arctan2((xn - x) * np.sign(self.dx), (yn - y) * np.sign(self.dy))
            seno, coseno = np.sin(th), np.cos(th)
        fuori = (fi < 0) | (fi > self.nx - 1) | (fj < 0) | (fj > self.ny - 1)
        j0 = np.clip(np.floor(fj).astype(int), 0, self.ny - 2)
        i0 = np.clip(np.floor(fi).astype(int), 0, self.nx - 2)
        return j0, np.clip(fj - j0, 0, 1), i0, np.clip(fi - i0, 0, 1), fuori, seno, coseno


def interpola(f, w):
    j0, wy, i0, wx, fuori, _, _ = w
    v = ((1 - wy) * ((1 - wx) * f[j0, i0] + wx * f[j0, i0 + 1])
         + wy * ((1 - wx) * f[j0 + 1, i0] + wx * f[j0 + 1, i0 + 1]))
    return np.where(fuori, np.nan, v)


def leggi(percorso):
    """{(rif, passo_ore): {nome: campo 2D}} e la prima maniglia per la griglia."""
    dati, prima = {}, None
    with open(percorso, "rb") as fh:
        while True:
            h = ec.codes_grib_new_from_file(fh)
            if h is None:
                break
            sn = ec.codes_get(h, "shortName")
            liv = ec.codes_get(h, "typeOfLevel")
            if sn in VOLUTI and liv in ("heightAboveGround", "meanSea", "surface"):
                if prima is None:
                    prima = ec.codes_clone(h)
                rif = datetime.strptime(f"{ec.codes_get(h, 'dataDate')}{ec.codes_get(h, 'dataTime'):04d}",
                                        "%Y%m%d%H%M").replace(tzinfo=timezone.utc)
                passo = int(ec.codes_get(h, "endStep"))
                nx, ny = ec.codes_get(h, "Nx"), ec.codes_get(h, "Ny")
                v = ec.codes_get_values(h).reshape(ny, nx)
                dati.setdefault((rif, passo), {})[VOLUTI[sn]] = v
            ec.codes_release(h)
    return dati, prima


def main():
    insieme, entrata, uscita = sys.argv[1:4]
    os.makedirs(uscita, exist_ok=True)
    dati, prima = leggi(entrata)
    if not dati:
        sys.exit("nessun campo utile nel pacchetto")
    src = Sorgente(prima)
    rif = min(k[0] for k in dati)
    passi = sorted(p for (r, p) in dati if r == rif)
    print(f"{insieme}: griglia {src.tipo} {src.nx}x{src.ny}, vento relativo alla griglia {src.rel}, scansione {src.scansione}, "
          f"corsa {rif:%Y-%m-%d %H} UTC, passi {passi[0]}-{passi[-1]} ({len(passi)})")
    nomi = []
    for z in ZONE:
        lats, lons = griglia_zona(z)
        w = src.pesi(lats, lons)
        nome = f"italiameteo_{insieme.lower().replace('_', '-')}_{z}_{rif:%Y%m%d%H}.grb2"
        n = 0
        with open(os.path.join(uscita, nome), "wb") as fo:
            for p in passi:
                c = dati[(rif, p)]
                if not all(k in c for k in ("u10", "v10")):
                    continue
                u, v = interpola(c["u10"], w), interpola(c["v10"], w)
                if src.rel and w[5] is not None:
                    u, v = u * w[6] - v * w[5], u * w[5] + v * w[6]
                campi = {"u10": u, "v10": v}
                for k in ("prmsl", "t2m"):
                    if k in c:
                        campi[k] = interpola(c[k], w)
                for k, val in campi.items():
                    if np.isnan(val).any():
                        val = np.where(np.isnan(val), np.nanmean(val), val)
                    h = messaggio(val, lats, lons, rif, p * 60, CAMPO[k])
                    ec.codes_write(h, fo)
                    ec.codes_release(h)
                    n += 1
        mb = os.path.getsize(os.path.join(uscita, nome)) / 1e6
        print(f"  {nome}: {len(lats)}x{len(lons)} punti, {n} messaggi, {mb:.1f} MB")
        nomi.append(nome)
    with open(os.path.join(uscita, "fatti.txt"), "a") as f:
        f.write("\n".join(nomi) + "\n")


if __name__ == "__main__":
    main()
