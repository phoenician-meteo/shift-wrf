"""Applica una variante al namelist.input (19/12: prove gemelle senza toccare la previsione di ogni giorno).

    python variante.py namelist.input variante.txt

Il file della variante ha righe "gruppo chiave = valore" (per esempio "physics slope_rad = 0, 1, 1,");
la chiave viene sostituita se c'è nel gruppo, altrimenti aggiunta in fondo al gruppo. Righe vuote e # ignorate.
"""
import re
import sys

nl, var = sys.argv[1], sys.argv[2]
# 20/12: le righe che cominciano con "dopo_real" valgono solo per wrf.exe (seconda chiamata con --dopo-real),
# per esempio la fine anticipata di un dominio interno, che real.exe non accetta se è meno di interval_seconds
dopo = "--dopo-real" in sys.argv
righe = open(nl).read().split("\n")
for r in open(var):
    r = r.split("#")[0].strip()
    if not r:
        continue
    if r.startswith("dopo_real"):
        if not dopo:
            continue
        r = r[len("dopo_real"):].strip()
    elif dopo:
        continue
    gruppo, resto = r.split(None, 1)
    chiave, valore = [x.strip() for x in resto.split("=", 1)]
    i0 = next(i for i, x in enumerate(righe) if x.strip().lower() == "&" + gruppo)
    i1 = next(i for i in range(i0, len(righe)) if righe[i].strip() == "/")
    nuova = f" {chiave:<24} = {valore}"
    for i in range(i0, i1):
        if re.match(rf"\s*{re.escape(chiave)}\s*=", righe[i]):
            righe[i] = nuova
            break
    else:
        righe.insert(i1, nuova)
    print(f"variante: &{gruppo} {chiave} = {valore}", file=sys.stderr)
open(nl, "w").write("\n".join(righe))
