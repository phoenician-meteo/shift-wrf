"""Confronto fisso con le stazioni (19/12, punto 5): il vento dei GRIB di Phoenician contro le misure.

    python verifica_stazioni.py USCITA.md GRIB [GRIB ...]

Stazioni: i METAR degli aeroporti (archivio IEM, Iowa State: vento medio di 10 minuti a 10 m, ogni 30 minuti):
Punta Raisi (LICJ) e Boccadifalco (LICP) per il golfo di Palermo, più gli altri aeroporti siciliani se cadono
nel GRIB. Per ogni stazione e ogni file: la cella più vicina (di terra se la stazione è a terra), le ore in comune,
scarto medio e quadratico della velocità (nodi), scarto medio della direzione (gradi, sopra i 4 nodi).
Il METAR dà i nodi interi e la direzione a 10°: sotto 1 nodo di scarto medio non si distingue.
"""
import csv
import datetime as dt
import io
import math
import os
import sys
import urllib.request
from collections import defaultdict

import eccodes as ec
import numpy as np

STAZIONI = {"LICJ": "Palermo Punta Raisi", "LICP": "Palermo Boccadifalco", "LICT": "Trapani Birgi",
            "LICC": "Catania", "LICR": "Reggio Calabria", "LICD": "Lampedusa", "LICG": "Pantelleria", "LICB": "Comiso"}
KN = 1.943844


def leggi_grib(f):
    campi, lat, lon = defaultdict(dict), None, None
    with open(f, "rb") as fh:
        while (h := ec.codes_grib_new_from_file(fh)) is not None:
            sn = ec.codes_get(h, "shortName")
            if sn in ("10u", "10v"):
                r = dt.datetime.strptime(f"{ec.codes_get(h, 'dataDate')}{ec.codes_get(h, 'dataTime'):04d}", "%Y%m%d%H%M")
                un = ec.codes_get(h, "indicatorOfUnitOfTimeRange")
                st = ec.codes_get(h, "forecastTime")
                t = r + (dt.timedelta(minutes=st) if un == 0 else dt.timedelta(hours=st))
                ni, nj = ec.codes_get(h, "Ni"), ec.codes_get(h, "Nj")
                if lat is None:
                    lat = ec.codes_get_array(h, "latitudes").reshape(nj, ni)
                    lon = ec.codes_get_array(h, "longitudes").reshape(nj, ni)
                campi[t][sn] = ec.codes_get_values(h).reshape(nj, ni)
            ec.codes_release(h)
    return campi, lat, lon


def metar(t0, t1):
    q = "&".join(f"station={s}" for s in STAZIONI)
    url = (f"https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?{q}&data=sknt&data=drct&tz=Etc/UTC&format=onlycomma"
           f"&latlon=yes&missing=empty&trace=empty&report_type=3&report_type=4"
           f"&year1={t0.year}&month1={t0.month}&day1={t0.day}&year2={t1.year}&month2={t1.month}&day2={t1.day}")
    testo = urllib.request.urlopen(url, timeout=120).read().decode()
    oss, pos = defaultdict(dict), {}
    for r in csv.DictReader(io.StringIO(testo)):
        if not r.get("sknt"):
            continue
        t = dt.datetime.strptime(r["valid"], "%Y-%m-%d %H:%M")
        oss[r["station"]][t] = (float(r["sknt"]), float(r["drct"]) if r.get("drct") else None)
        pos[r["station"]] = (float(r["lat"]), float(r["lon"]))
    return oss, pos


def ddiff(a, b):
    return (a - b + 180) % 360 - 180


usc, files = sys.argv[1], sys.argv[2:]
modelli = {os.path.basename(f): leggi_grib(f) for f in files}
tutti = sorted({t for c, _, _ in modelli.values() for t in c})
oss, pos = metar(tutti[0] - dt.timedelta(days=1), tutti[-1] + dt.timedelta(days=1))
righe = ["# Verifica contro le stazioni (METAR, archivio IEM)", "",
         "| file | stazione | ore | vento misurato | scarto medio | scarto quadratico | scarto direzione |",
         "|---|---|---|---|---|---|---|"]
for nome, (campi, lat, lon) in modelli.items():
    for st, (sla, slo) in sorted(pos.items()):
        if not (lat.min() < sla < lat.max() and lon.min() < slo < lon.max()):
            continue
        d = np.hypot((lat - sla) * 111, (lon - slo) * 111 * math.cos(math.radians(sla)))
        j, i = np.unravel_index(np.argmin(d), d.shape)
        dv, dd, mis = [], [], []
        for t, uv in campi.items():
            if "10u" not in uv or "10v" not in uv:
                continue
            o = next((oss[st][x] for x in (t, t - dt.timedelta(minutes=10), t + dt.timedelta(minutes=10),
                                            t - dt.timedelta(minutes=20), t + dt.timedelta(minutes=20)) if x in oss[st]), None)
            if o is None:
                continue
            u, v = uv["10u"][j, i], uv["10v"][j, i]
            sp = math.hypot(u, v) * KN
            di = (math.degrees(math.atan2(-u, -v)) + 360) % 360
            dv.append(sp - o[0]); mis.append(o[0])
            if o[1] is not None and o[0] >= 4:
                dd.append(ddiff(di, o[1]))
        if dv:
            righe.append(f"| {nome} | {STAZIONI.get(st, st)} | {len(dv)} | {np.mean(mis):.1f} kn | {np.mean(dv):+.1f} kn | "
                         f"{math.sqrt(np.mean(np.square(dv))):.1f} kn | "
                         + (f"{np.mean(dd):+.0f}° (±{np.std(dd):.0f}°, {len(dd)} ore)" if dd else "—") + " |")
righe += ["", "Scarto medio > 0: il modello dà più vento della stazione. Le stazioni sono a terra (aeroporti):",
          "Punta Raisi è sul mare ma con la montagna alle spalle, Boccadifalco è dentro la Conca d'Oro."]
open(usc, "w").write("\n".join(righe) + "\n")
print("\n".join(righe))
