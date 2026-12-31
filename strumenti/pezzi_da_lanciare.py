"""I pezzi di ogni giorno delle aree accese (aree/<area>/scheda.json, "ogni_giorno": true), nell'ordine della scheda.

    python strumenti/pezzi_da_lanciare.py CORSA TITOLI_GIA_LANCIATI.txt

Stampa una riga per ogni pezzo non ancora lanciato: area corsa inizio ore max_dom tardi domini_grib avvio.
La Sicilia non passa di qui: la lancia phoenician_largo.yml, prima di tutte."""
import glob
import json
import os
import sys

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def accese():
    s = [json.load(open(f)) for f in glob.glob(os.path.join(RADICE, "aree", "*", "scheda.json"))]
    return sorted((x for x in s if x.get("ogni_giorno")), key=lambda x: (x.get("ordine", 9), x["nome"]))


if __name__ == "__main__":
    corsa, gia = sys.argv[1], open(sys.argv[2]).read()
    for s in accese():
        p = s["pezzi"]
        for i in p["inizi"]:
            if f"Prova WRF · {s['nome']} · corsa {corsa} +{i} · {p['ore']} h" not in gia:
                print(s["nome"], corsa, i, p["ore"], p["max_dom"], p["tardi"], p["domini_grib"], p["avvio"])
