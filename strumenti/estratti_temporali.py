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

RD, CP, LV, EPS = 287.04, 1004.0, 2.5e6, 0.622


def es(t):  # pressione di vapore saturo (Pa), t in K
    return 611.2 * np.exp(17.67 * (t - 273.15) / (t - 29.65))


def theta_e(t, p, q):  # temperatura potenziale equivalente (Bolton semplificata)
    return t * (1e5 / p) ** (RD / CP) * np.exp(LV * q / (CP * t))


def cape(t, p, q, z):
    """MUCAPE (J/kg): particella con la theta-e più alta nei 300 hPa più bassi, sollevata in modo
    pseudoadiabatico; somma della spinta positiva (temperatura virtuale) dal livello di condensazione in su.
    t, p, q, z: (livelli, y, x), dal basso. Approssimata, per i casi studio."""
    the = theta_e(t, p, q)
    basso = p > (p[0] - 30000.)
    k0 = np.argmax(np.where(basso, the, -1), axis=0)
    the0 = np.take_along_axis(the, k0[None], 0)[0]
    q0 = np.take_along_axis(q, k0[None], 0)[0]
    tv_amb = t * (1 + 0.61 * q)
    tp = np.take_along_axis(t, k0[None], 0)[0] * np.ones_like(t)
    # risalita: sotto la saturazione secca (theta costante), poi umida (theta-e costante)
    th0 = np.take_along_axis(t * (1e5 / p) ** (RD / CP), k0[None], 0)[0]
    tsecca = th0[None] * (p / 1e5) ** (RD / CP)
    qs_secca = EPS * es(tsecca) / (p - es(tsecca))
    satura = qs_secca <= q0[None]
    tu = tsecca.copy()
    for _ in range(12):  # Newton su theta_e(T, p, qs(T)) = the0
        qs = EPS * es(tu) / (p - es(tu))
        f = theta_e(tu, p, qs) - the0[None]
        d = (theta_e(tu + 0.1, p, EPS * es(tu + 0.1) / (p - es(tu + 0.1))) - theta_e(tu, p, qs)) / 0.1
        tu = tu - f / np.maximum(d, 1e-3)
    qp = np.where(satura, EPS * es(tu) / (p - es(tu)), q0[None])
    tp = np.where(satura, tu, tsecca)
    sopra = np.arange(t.shape[0])[:, None, None] >= k0[None]
    b = 9.81 * (tp * (1 + 0.61 * qp) - tv_amb) / tv_amb
    dz = np.diff(z, axis=0, append=z[-1:])
    return np.sum(np.where(sopra & satura & (b > 0), b * dz, 0), axis=0)

ent, usc = sys.argv[1], sys.argv[2]
for dom in ("d01", "d02", "d03", "d04"):
    files = sorted(glob.glob(os.path.join(ent, f"wrfout_{dom}_*")))
    if not files:
        continue
    out = {k: [] for k in ("tempo", "u10", "v10", "raffica", "dbz_max", "dbz_1km", "pioggia", "w_su", "w_giu", "t2", "psfc", "cape", "sst", "u60", "v60", "vmax60")}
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
                # 20/12: vento a ~60 m sul suolo/mare (l'altezza dell'albero di una grande barca)
                zz6 = (nc["PH"][k] + nc["PHB"][k]) / 9.81
                zm6 = 0.5 * (zz6[1:] + zz6[:-1]) - nc["HGT"][k]
                uu = 0.5 * (nc["U"][k][:, :, 1:] + nc["U"][k][:, :, :-1]); vv = 0.5 * (nc["V"][k][:, 1:, :] + nc["V"][k][:, :-1, :])
                i6 = np.argmin(np.abs(zm6 - 60), axis=0)[None]
                out["u60"].append(np.take_along_axis(uu, i6, 0)[0].astype("f4")); out["v60"].append(np.take_along_axis(vv, i6, 0)[0].astype("f4"))
                basso = zm6 < 120
                out["vmax60"].append(np.where(basso, np.hypot(uu, vv), 0).max(0).astype("f4"))
                w = nc["W"][k]
                out["w_su"].append(w.max(0).astype("f4")); out["w_giu"].append(w.min(0).astype("f4"))
                out["t2"].append(nc["T2"][k].astype("f4")); out["psfc"].append(nc["PSFC"][k].astype("f4"))
                if "SST" in nc.variables:
                    out["sst"].append(nc["SST"][k].astype("f4"))
                # CAPE solo ai minuti 00 (è lenta), altrove ripete l'ultima
                if out["tempo"][-1][14:16] == "00" or not out["cape"]:
                    tk = (nc["T"][k] + 300.) * ((nc["P"][k] + nc["PB"][k]) / 1e5) ** (RD / CP)
                    pp = nc["P"][k] + nc["PB"][k]
                    zz = (nc["PH"][k] + nc["PHB"][k]) / 9.81
                    zz = 0.5 * (zz[1:] + zz[:-1])
                    out["cape"].append(cape(tk, pp, np.maximum(nc["QVAPOR"][k], 1e-8), zz).astype("f4"))
                else:
                    out["cape"].append(out["cape"][-1])
    np.savez_compressed(f"{usc}_{dom}.npz", **{k: np.array(v) for k, v in out.items() if len(v) or k in ("lat", "lon", "hgt", "mare")})
    print(dom, len(out["tempo"]), "istanti", out["tempo"][0], "→", out["tempo"][-1])
