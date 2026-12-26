#!/usr/bin/env python3
"""Unisce i pezzi d'indice dei rilievi (rilievi_<area>.json) nell'indice che Shift legge (rilievi.json).
Uso: unisci_rilievi.py <rilievi.json esistente o -> <pezzo>... > nuovo"""
import json, sys
base = {"fonte": "", "blocchi": {}}
if sys.argv[1] != "-":
    try:
        base = json.load(open(sys.argv[1]))
    except Exception:  # noqa: BLE001
        pass
for p in sys.argv[2:]:
    d = json.load(open(p))
    base["fonte"] = d.get("fonte", base.get("fonte", ""))
    base.setdefault("blocchi", {}).update(d.get("blocchi", {}))
json.dump(base, sys.stdout)
