"""Accende o spegne un'area nella previsione di ogni giorno, e dice a che ora uscirebbero tutte.

    python strumenti/accendi.py NOME si|no|conta [--forza]

"conta" non cambia niente. Con "si" l'area deve essere "pronta" (prova vera riuscita) e tutto deve finire entro le 02 UTC:
se no si ferma e dice perché. Il conto mette i pezzi in coda su 18 macchine dalle 09:40 UTC, nell'ordine vero:
Sicilia, poi le altre aree per numero d'ordine. Kothon e il golfo (22 macchine-ora la sera) vengono dopo e non sono nel conto."""
import heapq
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pezzi_da_lanciare import RADICE, accese

MACCHINE, VIA, CONTORNO = 18, 9 + 40 / 60, 0.35      # le ore fuori da WRF: preparazione, GRIB, salvataggi
SICILIA = {"nome": "sicilia-b", "pezzi": {"inizi": list(range(12, 79, 6))}, "stima": {"minuti_a_pezzo": 283}}


def orari(aree):
    libere = [VIA] * MACCHINE; heapq.heapify(libere); fuori = []
    for s in aree:
        fine = 0
        for _ in s["pezzi"]["inizi"]:
            t = heapq.heappop(libere) + s["stima"]["minuti_a_pezzo"] / 60 + CONTORNO
            heapq.heappush(libere, t); fine = max(fine, t)
        fuori.append((s["nome"], len(s["pezzi"]["inizi"]), fine))
    return fuori


def main():
    nome, cosa = sys.argv[1], sys.argv[2]
    f = os.path.join(RADICE, "aree", nome, "scheda.json")
    if not os.path.exists(f):
        sys.exit(f"FERMO: aree/{nome} non ha una scheda. Prima la fabbrica («Fabbrica di un'area»)")
    s = json.load(open(f)); altre = [x for x in accese() if x["nome"] != nome]
    lista = sorted(altre + ([] if cosa == "no" else [s]), key=lambda x: (x.get("ordine", 9), x["nome"]))
    o = orari([SICILIA] + lista)
    print("| Area | Pezzi | Pronta verso (ora italiana d'inverno) |\n|---|---|---|")
    for n, k, t in o:
        h = t + 1; print(f"| {n} | {k} | {int(h) % 24:02d}:{int(h % 1 * 60):02d}{' del giorno dopo' if h >= 24 else ''} |")
    if cosa == "conta":
        return
    if cosa == "si" and "--forza" not in sys.argv:
        if s["stato"] != "pronta":
            sys.exit(f"FERMO: {nome} è «{s['stato']}», non «pronta»: serve una prova riuscita")
        if o[-1][2] > 26:
            sys.exit("FERMO: l'ultima area finirebbe dopo le 02 UTC. Spegni un'area, o usa maglie più larghe")
    s["ogni_giorno"] = cosa == "si"
    json.dump(s, open(f, "w"), ensure_ascii=False, indent=1)
    print(f"\n{nome}: {'accesa' if s['ogni_giorno'] else 'spenta'}. L'orologio la segue dal prossimo giro.")


if __name__ == "__main__":
    main()
