"""L'esito della prova di un'area della fabbrica: i tempi veri, i pezzi rifatti sui tempi veri, e se è pronta.

    python strumenti/area_esito.py NOME CARTELLA_REGISTRI CORSA INIZIO ORE

Legge catena.txt, tempi.md, costa.md, controllo.md e grib.txt (i nomi nella release) e aggiorna aree/NOME/scheda.json.
Stati: "pronta" (si può accendere), "stretta" (gira, ma i pezzi vanno accorciati: già fatto nella scheda), "ferma" (con il perché).
"""

import datetime as dt
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import area_nuova as F


def main():
    nome, cart, corsa, inizio, ore = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    percorso = os.path.join(os.path.dirname(F.QUI), "aree", nome, "scheda.json")
    s = json.load(open(percorso))

    def leggi(n):
        try:
            return open(os.path.join(cart, n), errors="replace").read()
        except OSError:
            return ""
    catena, tempi, grib = leggi("catena.txt"), leggi("tempi.md"), leggi("grib.txt")
    m = re.search(r"^wrf: codice (\d+) in (\d+) s", catena, re.M)
    libera = [float(x) for x in re.findall(r"memoria libera ([\d.]+) GB", catena)]
    mis = {"quando": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "corsa": corsa, "inizio": inizio, "ore": ore}
    perche = []
    if not m:
        fermo = [r for r in catena.splitlines() if re.search(r"non ha prodotto|non è riuscito|FERMO|non coperte|non disponibile", r)]
        perche.append("WRF non è partito: " + (fermo[-1][:200] if fermo else "vedi il registro del lavoro"))
    elif m.group(1) != "0" or "SUCCESS COMPLETE WRF" not in catena:
        perche.append("WRF ha superato il tetto di tempo" if m.group(1) == "124" else f"WRF si è fermato (codice {m.group(1)}): di solito un pendio troppo ripido, cercare «cfl» nel registro")
    somme = {int(d): float(x) for d, x in re.findall(r"^\| d0(\d) \| \d+ \| (\d+) \|", tempi, re.M)}
    n = len(s["domini"])
    if m and somme.get(1) and somme.get(n) and not perche:
        ult = somme[n] / (ore - F.RITARDO) / 60                       # la maglia fine gira ore - 3
        resto = (somme[1] - somme[n]) / ore / 60                      # le altre girano sempre
        if n == 1:                                                    # griglia unica: gira per tutto il pezzo
            ult, resto = somme[1] / ore / 60, 0.0
        mis.update(minuti_wrf=round(int(m.group(2)) / 60), minuti_per_ora=[round(ult, 1)] if n == 1 else [round(resto, 1), round(ult, 1)],
                   memoria_libera_gb=min(libera) if libera else None)
        # Una prova sola può capitare su una macchina veloce (il 30/12 lo stesso pezzo andava da 203 a 262 minuti):
        # la misura può accorciare i pezzi, mai allungarli. Il 29/12 un pezzo da 13 ore allungato così non è finito.
        st = s["stima"]["minuti_per_ora"]
        ore2, buone, inizi, minuti = F.pezzi([max(ult, st[-1])] if n == 1 else [max(resto, sum(st[:-1])), max(ult, st[-1])], s["chiesto"]["giorni"])
        s["stima"].update(minuti_a_pezzo=round(minuti), lenta=round(minuti * F.LENTA), ore_macchina_al_giorno=round(len(inizi) * minuti / 60, 1))
        if (ore2, inizi) != (s["pezzi"]["ore"], s["pezzi"]["inizi"]):
            perche.append(f"pezzi rifatti sui tempi veri: da {s['pezzi']['ore']} a {ore2} ore")
            s["pezzi"].update(ore=ore2, buone=buone, inizi=inizi)
            s["stato"] = "stretta" if ore2 < ore else "pronta"
        else:
            s["stato"] = "pronta"
        if libera and min(libera) < 1.5:
            perche.append(f"memoria al limite: {min(libera)} GB liberi")
    elif not perche:
        perche.append("i tempi non si leggono dal registro")
    if f"_{nome}_{corsa}_h{inizio}_" not in grib and "minuti_wrf" in mis:
        perche.append("il GRIB non è nella release")
        s["stato"] = "ferma"
    if "minuti_wrf" not in mis:
        s["stato"] = "ferma"
    mis["note"] = perche
    s["misura"] = mis if "minuti_wrf" in mis else None                # se non è andata, la prossima prova si misura
    s["ultima_prova"] = mis
    json.dump(s, open(percorso, "w"), ensure_ascii=False, indent=1)
    p = s["pezzi"]
    print(f"### {nome}: **{s['stato']}**\n")
    if "minuti_wrf" in mis:
        print(f"- la prova di {ore} ore ha girato in {mis['minuti_wrf']} minuti")
        print(f"- previsione di {s['chiesto']['giorni']} giorni: {len(p['inizi'])} posti, pezzi da {p['ore']} ore, circa {s['stima']['minuti_a_pezzo'] / 60:.1f} ore l'uno")
    for x in perche:
        print(f"- {x}")
    c = leggi("costa.md")
    print("\n" + c if c else "")


if __name__ == "__main__":
    main()
