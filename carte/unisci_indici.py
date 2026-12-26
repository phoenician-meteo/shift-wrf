"""Unisce i pezzi d'indice delle aree fuori dal Mediterraneo (fondali_<area>.json, segni_<area>.json) agli indici che Shift
legge (fondali.json, segni.json), senza toccare le tessere del Mediterraneo. Le tessere delle aree hanno nomi diversi
(per esempio S43E147), quindi non si sovrappongono.
Uso: python unisci_indici.py <indice.json> <pezzo.json> [<pezzo.json> …]   (riscrive <indice.json>)
Richiesta di Giano del 26/12/2026 (carta nautica della Sydney Hobart)."""
import sys, json

dest = sys.argv[1]
base = json.load(open(dest))
# le tessere dell'emisfero sud sono tutte delle aree (il Mediterraneo è a nord): si rifanno dai pezzi di oggi
base["tiles"] = {k: v for k, v in base["tiles"].items() if not k.startswith("S")}
for p in sys.argv[2:]:
    pezzo = json.load(open(p))
    base["tiles"].update(pezzo["tiles"])
    src = pezzo.get("source", "")
    if src and src not in base.get("source", ""):
        base["source"] = base.get("source", "") + " · " + src
json.dump(base, open(dest, "w"), separators=(",", ":"), ensure_ascii=False)
print(f"{dest}: {len(base['tiles'])} tessere")
