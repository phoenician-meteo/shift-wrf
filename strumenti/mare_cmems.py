"""Mette nei met_em la temperatura del mare di Copernicus Marine (19/12, variante "mare").

    python mare_cmems.py CARTELLA_MET_EM AAAAMMGG_HH

Prende l'analisi L4 del Mediterraneo (satellite, ~1 km, un campo al giorno) del giorno prima della corsa
(l'ultima che c'era quando la corsa è partita), e la scrive in SST e SKINTEMP sulle celle di mare di ogni
met_em (LANDMASK = 0). Dove il satellite non c'è (porti, celle sotto costa) resta il valore di ECMWF.
Credenziali: CMEMS_USER, CMEMS_PASS. Dati: E.U. Copernicus Marine Service Information.
"""
import datetime as dt
import glob
import os
import sys

import numpy as np
from netCDF4 import Dataset
from scipy.interpolate import RegularGridInterpolator

import copernicusmarine as cm

cart, corsa = sys.argv[1], sys.argv[2]
giorno = (dt.datetime.strptime(corsa, "%Y%m%d_%H") - dt.timedelta(days=1)).strftime("%Y-%m-%d")
files = sorted(glob.glob(os.path.join(cart, "met_em.d0*.nc")))
lat = np.concatenate([Dataset(f)["XLAT_M"][0].ravel() for f in files[:1]])
lon = np.concatenate([Dataset(f)["XLONG_M"][0].ravel() for f in files[:1]])
s, n, w, e = lat.min() - .2, lat.max() + .2, lon.min() - .2, lon.max() + .2

CANDIDATI = ["cmems_SST_MED_SST_L4_NRT_OBSERVATIONS_010_004_c_V2", "cmems_SST_MED_SST_L4_NRT_OBSERVATIONS_010_004_a_V2",
             "cmems_SST_MED_SST_L4_REP_OBSERVATIONS_010_021"]
ds = None
for cid in CANDIDATI:
    try:
        ds = cm.open_dataset(dataset_id=cid, variables=["analysed_sst"], minimum_latitude=s, maximum_latitude=n,
                             minimum_longitude=w, maximum_longitude=e, start_datetime=giorno, end_datetime=giorno,
                             username=os.environ["CMEMS_USER"], password=os.environ["CMEMS_PASS"])
        print("mare da", cid, giorno)
        break
    except Exception as x:
        print("niente da", cid, ":", str(x)[:160])
if ds is None:
    sys.exit("nessuna temperatura del mare da Copernicus Marine")
sst = ds["analysed_sst"].isel(time=0).values.astype("f8")
la, lo = ds["latitude"].values, ds["longitude"].values
f = RegularGridInterpolator((la, lo), sst, bounds_error=False, fill_value=np.nan)

for fn in files:
    with Dataset(fn, "r+") as d:
        m = d["LANDMASK"][0] == 0
        xy = np.stack([d["XLAT_M"][0][m], d["XLONG_M"][0][m]], -1)
        nuovo = f(xy)
        ok = np.isfinite(nuovo)
        for v in ("SST", "SKINTEMP"):
            if v in d.variables:
                a = d[v][0]
                prima = a[m].copy()
                b = a[m]; b[ok] = nuovo[ok]; a[m] = b
                d[v][0] = a
        print(f"{os.path.basename(fn)}: {ok.sum()}/{m.sum()} celle di mare, scarto medio "
              f"{np.mean(nuovo[ok] - prima[ok]):+.2f} K, max {np.max(np.abs(nuovo[ok] - prima[ok])):.2f} K")
