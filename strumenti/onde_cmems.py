"""Le onde del Mediterraneo di Copernicus Marine (30/12, Giano: «a me serve tantissimo anche sapere l'onda»).

    python strumenti/onde_cmems.py USCITA

Le aree della fabbrica fuori da quel riquadro (aree/*/scheda.json, per esempio le Baleari) hanno un file loro: onde_<area>.npz e .json.

Scrive USCITA/onde_med.npz (interi a 16 bit) e USCITA/onde_med.json: ogni ora fino a 72 ore, poi ogni 3, sul riquadro
35-45,3 N 7-19,1 E. Il file va nella release «onde», da dove lo leggono le carte di pogoda (le chiavi di Copernicus stanno solo qui).
Variabili (nomi di Copernicus): VHM0 altezza significativa, VMDR direzione da cui viene, VTPK periodo di picco, VTM10 periodo medio,
*_WW mare vivo, *_SW1 e *_SW2 mare lungo, VCMX onda più alta (dalla cresta al cavo; VMXL è solo la cresta).
Dati: E.U. Copernicus Marine Service Information, https://doi.org/10.25423/cmcc/medsea_analysisforecast_wav_006_017_medwam4
"""
import datetime as dt
import json
import os
import sys

import copernicusmarine as cm
import numpy as np

ID = "cmems_mod_med_wav_anfc_4.2km_PT1H-i"
VOLUTE = ["VHM0", "VMDR", "VTPK", "VTM10", "VHM0_WW", "VMDR_WW", "VTM01_WW", "VHM0_SW1", "VMDR_SW1", "VTM01_SW1", "VHM0_SW2", "VMDR_SW2", "VTM01_SW2", "VCMX"]
S, N, W, E = 35.0, 45.3, 7.0, 19.1


def altre():
    """{area: riquadro} delle aree della fabbrica non coperte da onde_med; il margine e' quello della carta (pogoda/phoenician/zone.py)"""
    import glob
    fuori = {}
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "aree", "*", "scheda.json")):
        d = json.load(open(f)); q = next((x["riquadro"] for x in d["domini"][1:] if "riquadro" in x), None)
        if q:
            b = (q[0] - 1.95, q[1] + 1.95, q[2] - 1.3, q[3] + 1.3)
            if not (q[0] - .7 >= S and q[1] + .7 <= N and q[2] - .95 >= W and q[3] + .95 <= E):
                fuori[d["nome"]] = b
    return fuori


def main():
    os.makedirs(sys.argv[1], exist_ok=True)
    una(sys.argv[1], "med", (S, N, W, E))
    for nome, b in altre().items():
        try:
            print("\n==", nome, [round(x, 2) for x in b]); una(sys.argv[1], nome, b)
        except (Exception, SystemExit) as e:   # fuori dal Mediterraneo o servizio in ritardo: quella carta usa ECMWF
            print(nome, "niente onde:", type(e).__name__, e)


def una(uscita, nome, riq):
    S, N, W, E = riq
    ora = dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, minute=0, second=0, microsecond=0)
    ds = cm.open_dataset(dataset_id=ID, minimum_latitude=S, maximum_latitude=N, minimum_longitude=W, maximum_longitude=E,
                         start_datetime=(ora - dt.timedelta(hours=9)).isoformat(), end_datetime=(ora + dt.timedelta(days=11)).isoformat(),
                         username=os.environ["CMEMS_USER"], password=os.environ["CMEMS_PASS"])
    print("variabili:", list(ds.data_vars))
    T = [dt.datetime.fromisoformat(str(x)[:19]) for x in ds["time"].values]
    print("istanti:", len(T), T[0], T[-1])
    scelti = [i for i, t in enumerate(T) if t <= ora + dt.timedelta(hours=72) or t.hour % 3 == 0]
    T = [T[i] for i in scelti]
    if T[-1] < ora + dt.timedelta(hours=36):
        sys.exit("previsione troppo corta: non la salvo")
    fuori = {"lat": ds["latitude"].values.astype("f8"), "lon": ds["longitude"].values.astype("f8"),
             "t": np.array([int((t - dt.datetime(1970, 1, 1)).total_seconds() // 60) for t in T])}
    sub = ds.isel(time=scelti)
    for v in VOLUTE:
        if v not in ds.data_vars:
            print("manca", v); continue
        x = sub[v].values
        scala = 1 if v.startswith("VMDR") else 10 if v.startswith("VT") else 100
        fuori[v] = np.where(np.isfinite(x), np.round(np.nan_to_num(x) * scala), -32768).astype(np.int16)
        ok = np.isfinite(x)
        if v in ("VCMX", "VMXL"):
            print("   ", {k: ds[v].attrs.get(k) for k in ("standard_name", "long_name", "units")}, "rapporto con VHM0", round(float(np.nanmean(x) / np.nanmean(sub["VHM0"].values)), 2))
        print(f"{v}: min {np.nanmin(x):.2f} media {np.nanmean(x):.2f} max {np.nanmax(x):.2f}, valide {ok.mean():.2f}")
    # la corsa si riconosce dai campi: cambia quando cambia la previsione
    import hashlib
    k = len(T) // 2
    firma = hashlib.md5(fuori["VHM0"][k].tobytes() + str(T[-1]).encode()).hexdigest()[:6]
    np.savez_compressed(os.path.join(uscita, f"onde_{nome}.npz"), **fuori)
    json.dump({"fatto": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "firma": firma, "da": T[0].isoformat(), "a": T[-1].isoformat(),
               "variabili": [v for v in VOLUTE if v in fuori]}, open(os.path.join(uscita, f"onde_{nome}.json"), "w"))
    print("peso", os.path.getsize(os.path.join(uscita, f"onde_{nome}.npz")) / 1e6, "MB, firma", firma)


if __name__ == "__main__":
    main()
