"""Phoenician: neve, pioggia, temporali, umidità, nubi e sole in un GRIB2 a parte (1/1/2027).

Il file del vento (phoenician_...grb2, letto da Shift e dal sito) non cambia: questo si chiama meteo_phoenician_...grb2, stessa
griglia, istanti a ore intere. Lo chiama wrf_grib.py; da solo: python meteo_grib.py CARTELLA_WRFOUT CARTELLA_USCITA NOME DOMINI ORE_DI_AVVIO

Campi (disciplina/categoria/numero). "nell'ora" = l'ora che finisce all'istante:
    0/1/8    precipitazione totale nell'ora, mm
    0/1/15   neve nell'ora, mm di acqua (comprende il graupel)
    0/1/75   neve tonda (graupel) nell'ora, mm di acqua
    0/0/6    punto di rugiada a 2 m, K
    0/6/1    nubi totali, %          0/6/3  nubi basse (sotto 800 hPa), %
    0/4/7    sole che arriva al suolo, W/m2
    0/16/5   riflettività massima nella colonna e nell'ora, dBZ   (temporali)
    0/2/9    vento verso l'alto più forte nell'ora, m/s           (temporali)
Un campo che nelle uscite manca non si scrive e lo si dice nel registro.
"""
import glob
import os
import sys
from datetime import datetime, timezone

import numpy as np
import eccodes as ec

from wrf_grib import griglia_latlon, pesi, interpola, messaggio, maglia

# chiave: (disciplina, categoria, numero, superficie, livello, cifre decimali)
CAMPI = {
    "pr": (0, 1, 8, 1, 0, 1), "neve": (0, 1, 15, 1, 0, 1), "graupel": (0, 1, 75, 1, 0, 1),
    "td2m": (0, 0, 6, 103, 2, 1), "nubi": (0, 6, 1, 200, 0, 0), "nubi_basse": (0, 6, 3, 200, 0, 0),
    "sole": (0, 4, 7, 1, 0, 0), "dbz": (0, 16, 5, 200, 0, 0), "su": (0, 2, 9, 200, 0, 1),
}
SOMME = {"pr": ("RAINNC", "RAINC"), "neve": ("SNOWNC",), "graupel": ("GRAUPELNC",)}   # accumulate da WRF dalla partenza
MASSIMI = {"dbz": "REFD_MAX", "su": "W_UP_MAX"}                                        # massimi tra due uscite
DUE_D = ("RAINNC", "RAINC", "SNOWNC", "GRAUPELNC", "Q2", "PSFC", "SWDOWN", "REFD_MAX", "W_UP_MAX", "XLAT", "XLONG")


def leggi(percorso):
    import netCDF4
    uscita = []
    with netCDF4.Dataset(percorso) as nc:
        rif = datetime.strptime(nc.getncattr("SIMULATION_START_DATE"), "%Y-%m-%d_%H:%M:%S").replace(tzinfo=timezone.utc)
        dx = float(nc.getncattr("DX"))
        for k in range(nc.variables["Times"].shape[0]):
            t = "".join(c.decode() for c in nc.variables["Times"][k])
            d = {n: np.array(nc.variables[n][k], dtype=np.float32) for n in DUE_D if n in nc.variables}
            if all(n in nc.variables for n in ("CLDFRA", "P", "PB")):
                cl = np.array(nc.variables["CLDFRA"][k], dtype=np.float32)
                p = np.array(nc.variables["P"][k], dtype=np.float32) + np.array(nc.variables["PB"][k], dtype=np.float32)
                d["nubi"] = 100 * cl.max(axis=0)
                d["nubi_basse"] = 100 * np.where(p >= 80000.0, cl, 0.0).max(axis=0)
            quando = datetime.strptime(t, "%Y-%m-%d_%H:%M:%S").replace(tzinfo=timezone.utc)
            uscita.append((quando, rif, dx, d))
    return uscita


def rugiada(q2, psfc):
    e = np.maximum(q2 * psfc / (0.622 + q2), 1.0) / 611.2
    x = np.log(e)
    return 243.5 * x / (17.67 - x) + 273.15


def ora(per_minuto, m):
    """I campi da scrivere all'istante m (minuti dalla partenza, ora intera); per_minuto: minuti -> uscita di WRF."""
    d = per_minuto[m]
    out = {}
    prima = per_minuto.get(m - 60)
    finestra = [v for k, v in per_minuto.items() if m - 60 < k <= m]
    for nome, vv in SOMME.items():
        c = [v for v in vv if v in d]
        if c and prima is not None:
            out[nome] = np.maximum(sum(d[v] - prima[v] for v in c), 0.0)
    for nome, v in MASSIMI.items():
        if v in d:
            out[nome] = np.maximum(np.max(np.stack([x[v] for x in finestra]), axis=0), 0.0)
    if "Q2" in d and "PSFC" in d:
        out["td2m"] = rugiada(d["Q2"], d["PSFC"])
    if "SWDOWN" in d:
        out["sole"] = d["SWDOWN"]
    for nome in ("nubi", "nubi_basse"):
        if nome in d:
            out[nome] = d[nome]
    return out


def scrivi(cartella, uscita, nome, domini, avvio=0.0):
    for dom in domini:
        files = sorted(glob.glob(os.path.join(cartella, "**", f"wrfout_d0{dom}_*"), recursive=True))
        if not files:
            continue
        istanti = {}
        for f in files:
            for quando, rif, dx, d in leggi(f):
                istanti[round((quando - rif).total_seconds() / 60)] = d
        d0 = next(iter(istanti.values()))
        lats_u, lons_u = griglia_latlon(d0["XLAT"], d0["XLONG"], maglia(dx)[1])
        w = pesi(d0["XLAT"], d0["XLONG"], lats_u, lons_u)
        percorso = os.path.join(uscita, f"meteo_phoenician_{nome}_{maglia(dx)[0]}.grb2")
        scritti, massimi = set(), {}
        with open(percorso + ".tmp", "wb") as fo:
            for m in sorted(istanti):
                if m % 60 or m < avvio * 60:
                    continue
                for chiave, val in ora(istanti, m).items():
                    v = interpola(val, w)
                    h = messaggio(v, lats_u, lons_u, rif, m, (chiave,) + CAMPI[chiave])
                    ec.codes_write(h, fo)
                    ec.codes_release(h)
                    scritti.add(chiave)
                    massimi[chiave] = max(massimi.get(chiave, 0.0), float(v.max()))
        os.replace(percorso + ".tmp", percorso)
        print(f"{os.path.basename(percorso)}: {os.path.getsize(percorso) / 1e6:.2f} MB; massimi "
              + ", ".join(f"{k} {massimi[k]:.1f}" for k in sorted(massimi))
              + (f"; MANCANO: {', '.join(sorted(set(CAMPI) - scritti))}" if set(CAMPI) - scritti else ""), flush=True)


if __name__ == "__main__":
    a = sys.argv
    scrivi(a[1], a[2], a[3], [int(x) for x in a[4].split(",")], float(a[5]) if len(a) > 5 else 0.0)
