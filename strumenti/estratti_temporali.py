"""Estratti dei temporali dalle uscite di WRF (19/12, caso Porticello 19/8/2024).

    python estratti_temporali.py CARTELLA_USCITE USCITA_PREFISSO

Per ogni dominio un .npz con, per ogni istante: vento a 10 m (U10, V10), raffica massima dall'uscita prima
(WSPD10MAX), riflettività massima nella colonna (dBZ, come il radar), riflettività a 1 km, pioggia nell'intervallo,
velocità verticale massima su e giù nella colonna (W max/min: le correnti discendenti), T2, pressione al suolo.
"""
import glob
import os
import sys

import numpy as np
from netCDF4 import Dataset

ent, usc = sys.argv[1], sys.argv[2]
for dom in ("d01", "d02", "d03"):
    files = sorted(glob.glob(os.path.join(ent, f"wrfout_{dom}_*")))
    if not files:
        continue
    out = {k: [] for k in ("tempo", "u10", "v10", "raffica", "dbz_max", "dbz_1km", "pioggia", "w_su", "w_giu", "t2", "psfc")}
    prima = None
    for f in files:
        with Dataset(f) as nc:
            if "lat" not in out:
                out["lat"] = nc["XLAT"][0].astype("f4"); out["lon"] = nc["XLONG"][0].astype("f4")
                out["hgt"] = nc["HGT"][0].astype("f4"); out["mare"] = (nc["LANDMASK"][0] == 0)
            for k in range(len(nc["Times"])):
                out["tempo"].append(b"".join(nc["Times"][k]).decode())
                out["u10"].append(nc["U10"][k].astype("f4")); out["v10"].append(nc["V10"][k].astype("f4"))
                out["raffica"].append(nc["WSPD10MAX"][k].astype("f4") if "WSPD10MAX" in nc.variables else np.hypot(nc["U10"][k], nc["V10"][k]).astype("f4"))
                if "REFL_10CM" in nc.variables:
                    r = nc["REFL_10CM"][k]
                    out["dbz_max"].append(r.max(0).astype("f4"))
                    z = (nc["PH"][k] + nc["PHB"][k]) / 9.81
                    zm = 0.5 * (z[1:] + z[:-1]) - nc["HGT"][k]
                    i1 = np.argmin(np.abs(zm - 1000), axis=0)
                    out["dbz_1km"].append(np.take_along_axis(r, i1[None], 0)[0].astype("f4"))
                rn = nc["RAINNC"][k] + (nc["RAINC"][k] if "RAINC" in nc.variables else 0)
                out["pioggia"].append((rn - (prima if prima is not None else rn)).astype("f4")); prima = rn
                w = nc["W"][k]
                out["w_su"].append(w.max(0).astype("f4")); out["w_giu"].append(w.min(0).astype("f4"))
                out["t2"].append(nc["T2"][k].astype("f4")); out["psfc"].append(nc["PSFC"][k].astype("f4"))
    np.savez_compressed(f"{usc}_{dom}.npz", **{k: np.array(v) for k, v in out.items() if len(v) or k in ("lat", "lon", "hgt", "mare")})
    print(dom, len(out["tempo"]), "istanti", out["tempo"][0], "→", out["tempo"][-1])
