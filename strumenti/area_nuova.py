"""La fabbrica delle aree: da un nome e un riquadro scrive i domini, i conti e la scheda (30/12, Giano).

    python strumenti/area_nuova.py NOME "SUD NORD OVEST EST" [--maglie 3,1] [--fine "SUD NORD OVEST EST"]
                                   [--giorni 3] [--posti 12] [--aree aree] [--prova]

NOME      lettere minuscole, cifre e trattini (diventa aree/NOME).
riquadro  la zona da coprire bene con la seconda maglia. Il margine lo aggiunge lo strumento.
--maglie  in km, dalla più larga: due (3,1) o tre (3,1,0.333). Vanno bene anche altre, per esempio 3.6,1.2 oppure
          3,1.5,0.5: ogni maglia deve stare un numero intero di volte in quella prima (2, 3, 4 o 5).
--fine    con tre maglie, il riquadro della più fitta (tipico: 30 x 30 km, un golfo).
--prova   non scrive niente: stampa solo i conti.

Scrive aree/NOME/: namelist.input.modello e namelist.wps.modello (dal modello di alto-tirreno: stessa fisica),
riquadro_ecmwf, riquadro_dati (rilievo e costa), dati_wps (solo se serve un ritaglio suo dei dati di WPS), scheda.json.
Le velocità sono quelle misurate il 28-30/12 sulle macchine ARM; la prova vera le corregge nella scheda.
Solo libreria standard.
"""

import argparse
import datetime as dt
import json
import math
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
R = 6370.0                          # raggio della Terra di WRF, km
MODELLO = "alto-tirreno"
# microsecondi per colonna di 50 livelli e per passo, ARM a 4 nuclei. Misurati: 1 km 41-49 (alto-tirreno, sicilia-b,
# ligure-corsica, sicilia-c); 3 km 78-90; 333 m 73 su x64, riportato ad ARM con 1,25.
US = {"larga": 88.0, "mezzo": 46.0, "fine": 58.0}
LENTA = 1.30                        # margine fra il pezzo medio e il peggiore. Col vento forte il passo adattivo si accorcia: il 31/12 il pezzo +66
                                    # di sicilia-b (media 283 min) avrebbe chiesto circa 370 min, e si e' fermato due volte al tetto
TETTO_MIN = 325                     # WRF si ferma a 330 minuti
AVVIO = 4                           # ore di ogni pezzo che non si pubblicano
RITARDO = 3                         # la maglia fine si accende alla terza ora
PRIMO = 12                          # il primo pezzo parte 12 ore dopo la corsa delle 00
COLONNE_MAX = 165000                # sopra, la memoria (16 GB) è al limite: sicilia-c con 192.000 ne lasciava liberi 1,2
WPS_TIRRENO = (33.0, 47.0, 5.0, 21.5)


def ferma(testo):
    sys.exit("AREA NON FATTA: " + testo)


def y_merc(lat, lat0):
    return R * math.cos(math.radians(lat0)) * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))


def lat_merc(y, lat0):
    return math.degrees(2 * math.atan(math.exp(y / (R * math.cos(math.radians(lat0))))) - math.pi / 2)


def km_lon(lat0):
    return R * math.cos(math.radians(lat0)) * math.pi / 180


def quattro(testo, che):
    try:
        s, n, o, e = (float(x) for x in testo.replace(",", " ").split())
    except ValueError:
        ferma(f"{che}: servono quattro numeri, sud nord ovest est (con il punto)")
    if not (s < n and o < e):
        ferma(f"{che}: l'ordine è sud nord ovest est")
    return s, n, o, e


def rapporti(maglie):
    rr = [1]
    for a, b in zip(maglie, maglie[1:]):
        r = round(a / b)
        if r not in (2, 3, 4, 5) or abs(a / b - r) > 0.02:
            ferma(f"da {a:g} a {b:g} km il rapporto è {a / b:.2f}: deve essere 2, 3, 4 o 5")
        rr.append(r)
    return rr


def domini(riq, maglie, rr, fine):
    """Numero di celle e posizione di ogni dominio, con il centro della carta sul riquadro."""
    s, n, o, e = riq
    lat0, lon0 = round((s + n) / 2, 1), round((o + e) / 2, 4)
    yc = (y_merc(s, lat0) + y_merc(n, lat0)) / 2
    if len(maglie) == 1:                                # griglia unica (1/1/2027, Egeo a 3 km): 10 celle di cornice intorno
        dx = maglie[0]
        nx = math.ceil(((e - o) * km_lon(lat0) + 20 * dx) / dx)
        ny = math.ceil((y_merc(n, lat0) - y_merc(s, lat0) + 20 * dx) / dx)
        mx, my = nx * dx / 2, ny * dx / 2
        return [{"nx": nx, "ny": ny, "i": 1, "j": 1, "dx": dx, "km": [round(nx * dx), round(ny * dx)],
                 "riquadro": [round(lat_merc(yc - my, lat0), 3), round(lat_merc(yc + my, lat0), 3),
                              round(lon0 - mx / km_lon(lat0), 3), round(lon0 + mx / km_lon(lat0), 3)]}], lat0, lon0, round(lat_merc(yc, lat0), 4)
    dx1, dx2 = maglie[0], maglie[1]
    margine = 5 * dx2                                   # la cornice del 1 km non si pubblica
    largo = (e - o) * km_lon(lat0) + 2 * margine
    alto = y_merc(n, lat0) - y_merc(s, lat0) + 2 * margine
    px, py = math.ceil(largo / dx1), math.ceil(alto / dx1)
    bordo = max(20, math.ceil(90 / dx1))                # 90 km di maglia larga intorno
    d = [{"nx": px + 2 * bordo, "ny": py + 2 * bordo, "i": 1, "j": 1, "dx": dx1},
         {"nx": px * rr[1], "ny": py * rr[1], "i": bordo + 1, "j": bordo + 1, "dx": dx2}]
    if len(maglie) == 3:
        fs, fn, fo, fe = fine
        x0, y0 = -px * dx1 / 2, yc - py * dx1 / 2       # angolo in basso a sinistra del secondo dominio
        dx3 = maglie[2]
        m = 5 * dx3
        xa = (fo - lon0) * km_lon(lat0) - m - x0
        ya = y_merc(fs, lat0) - m - y0
        nx = math.ceil(((fe - fo) * km_lon(lat0) + 2 * m) / dx2)
        ny = math.ceil((y_merc(fn, lat0) - y_merc(fs, lat0) + 2 * m) / dx2)
        i, j = int(xa / dx2) + 1, int(ya / dx2) + 1
        if min(i, j) < 11 or i + nx > d[1]["nx"] - 10 or j + ny > d[1]["ny"] - 10:
            ferma("il riquadro fine deve stare dentro quello grande, ad almeno 10 celle dal suo bordo")
        d.append({"nx": nx * rr[2], "ny": ny * rr[2], "i": i, "j": j, "dx": dx3})
    for k in d:
        km_x, km_y = k["nx"] * k["dx"], k["ny"] * k["dx"]
        k["km"] = [round(km_x), round(km_y)]
    # estremi in gradi
    for k, dom in enumerate(d):
        if k < 2:
            cx, cy = 0.0, yc
            mx, my = dom["nx"] * dom["dx"] / 2, dom["ny"] * dom["dx"] / 2
            a, b, c, f = cy - my, cy + my, cx - mx, cx + mx
        else:
            a = y0 + (dom["j"] - 1) * dx2
            b = a + dom["ny"] * dom["dx"]
            c = x0 + (dom["i"] - 1) * dx2
            f = c + dom["nx"] * dom["dx"]
        dom["riquadro"] = [round(lat_merc(a, lat0), 3), round(lat_merc(b, lat0), 3),
                           round(lon0 + c / km_lon(lat0), 3), round(lon0 + f / km_lon(lat0), 3)]
    return d, lat0, lon0, round(lat_merc(yc, lat0), 4)


def passi(maglie, rr):
    """Passo di calcolo. Con due maglie si adatta da solo (fino a 9 s per km, come ogni giorno); con tre è fisso e corto,
    come Kothon: sotto il chilometro sui pendii ripidi il passo lungo non è mai stato provato."""
    adatta = len(maglie) < 3
    base = int(6 * maglie[0])
    rt = [1] + rr[1:2]
    if len(maglie) == 3:
        p2 = base / rr[1]
        rt.append(max(rr[2], math.ceil(p2 / (4.5 * maglie[2]) - 0.02)))
    if adatta:                                          # il passo largo è un multiplo esatto di quello fine, se no WRF accorcia il fine
        fino = int(9 * maglie[-1])
        veri = [float(fino * r) for r in (rr[1], 1)] if len(maglie) == 2 else [float(fino)]
    else:
        veri = [base, base / rt[1], base / rt[1] / rt[2]]
    return adatta, base, rt, veri


def conto(d, veri):
    """Minuti di macchina per ora di previsione, dominio per dominio."""
    nomi = ["larga", "mezzo", "fine"]
    return [dom["nx"] * dom["ny"] * US[nomi[k]] * 1e-6 * 3600 / veri[k] / 60 for k, dom in enumerate(d)]


def pezzi(costo, giorni):
    """La durata di pezzo più lunga che sta nel tetto anche sulla macchina lenta. ECMWF dà i dati ogni 3 ore: si parte solo lì."""
    ore_tot = giorni * 24
    for buone in (18, 15, 12, 9, 6, 3):
        ore = buone + AVVIO
        minuti = costo[0] * ore + (costo[1] * ore if len(costo) == 3 else 0) + (costo[-1] * (ore - RITARDO) if len(costo) > 1 else 0)
        if minuti * LENTA <= TETTO_MIN:
            n = math.ceil(ore_tot / buone)
            return ore, buone, [PRIMO + buone * k for k in range(n)], minuti
    ferma("l'area è troppo grande: nemmeno un pezzo di 7 ore finisce in tempo. Stringi il riquadro o allarga la maglia")


def riga(testo, chiave, valori):
    nuovo, n = re.subn(rf"(?m)^(\s*{chiave}\s*=).*$", lambda m: m.group(1) + " " + ", ".join(str(v) for v in valori) + ",", testo)
    if n != 1:
        ferma(f"nel modello la riga {chiave} compare {n} volte")
    return nuovo


def scrivi(cart, d, maglie, rr, lat0, lon0, lat_c, adatta, base, rt):
    aree = os.path.dirname(cart)
    ing = open(os.path.join(aree, MODELLO, "namelist.input.modello")).read()
    wps = open(os.path.join(aree, MODELLO, "namelist.wps.modello")).read()
    n = len(d)
    # i modelli hanno tre colonne; con due maglie la terza resta, spenta, con valori che stanno in piedi
    we = [k["nx"] + 1 for k in d] + [31] * (3 - n)
    sn = [k["ny"] + 1 for k in d] + [31] * (3 - n)
    ip = [k["i"] for k in d] + [11] * (3 - n)
    jp = [k["j"] for k in d] + [11] * (3 - n)
    r3 = rr + [3] * (3 - n)
    t3 = rt + [3] * (3 - n)
    m3 = [1000 * m for m in maglie] + [1000 * maglie[-1] / 3] * (3 - n)
    dxs = [m3[0]]
    for r in r3[1:]:
        dxs.append(dxs[-1] / r)                          # esatte, non 333
    dxt = [f"{x:.3f}".rstrip("0").rstrip(".") for x in dxs]
    for c, v in (("e_we", we), ("e_sn", sn), ("dx", dxt), ("dy", dxt), ("i_parent_start", ip), ("j_parent_start", jp),
                 ("parent_grid_ratio", r3), ("parent_time_step_ratio", t3), ("time_step", [base])):
        ing = riga(ing, c, v)
    # con un rapporto pari WRF non può riportare la maglia fine su quella larga
    ing = riga(ing, "feedback", [0 if any(r % 2 == 0 for r in rr[1:]) else 1])
    if n == 3:                                          # la maglia fine si accende tardi: prende dal suo file solo i campi fissi
        ing = riga(ing, "fine_input_stream", [0, 0, 2])
    if adatta:
        for c, v in (("starting_time_step", 6), ("max_time_step", 9), ("min_time_step", 3)):
            fino = int(v * maglie[-1] + 1e-6)
            ing = riga(ing, c, [fino * rr[1], fino, -1] if len(maglie) == 2 else [fino, fino, -1])
    else:
        ing = re.sub(r"(?m)^ (use_adaptive_time_step|step_to_output_time|target_cfl|target_hcfl|max_step_increase_pct|"
                     r"starting_time_step|max_time_step|min_time_step)\s*=.*\n", "", ing)
    for c, v in (("e_we", we), ("e_sn", sn), ("i_parent_start", ip), ("j_parent_start", jp), ("parent_grid_ratio", r3),
                 ("dx", [dxt[0]]), ("dy", [dxt[0]]), ("ref_lat", [lat_c]), ("ref_lon", [lon0]), ("truelat1", [lat0]),
                 ("stand_lon", [lon0])):
        wps = riga(wps, c, v)
    os.makedirs(cart, exist_ok=True)
    open(os.path.join(cart, "namelist.input.modello"), "w").write(ing)
    open(os.path.join(cart, "namelist.wps.modello"), "w").write(wps)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("nome"); p.add_argument("riquadro")
    p.add_argument("--maglie", default="3,1"); p.add_argument("--fine", default="")
    p.add_argument("--giorni", type=int, default=3); p.add_argument("--posti", type=int, default=12)
    p.add_argument("--aree", default=os.path.join(os.path.dirname(QUI), "aree")); p.add_argument("--prova", action="store_true")
    p.add_argument("--rifai", action="store_true", help="riscrive un'area fatta dalla fabbrica")
    a = p.parse_args()
    if not re.fullmatch(r"[a-z][a-z0-9-]{2,30}", a.nome):
        ferma("il nome: lettere minuscole, cifre e trattini")
    cart = os.path.join(os.path.abspath(a.aree), a.nome)
    if os.path.exists(cart) and not a.prova and not (a.rifai and os.path.exists(os.path.join(cart, "scheda.json"))):
        ferma(f"aree/{a.nome} esiste già")
    if a.rifai and not a.prova and json.load(open(os.path.join(cart, "scheda.json"))).get("ogni_giorno"):
        ferma(f"{a.nome} è accesa ogni giorno: prima si spegne")
    riq = quattro(a.riquadro, "riquadro")
    maglie = [float(x) for x in a.maglie.split(",")]
    if len(maglie) not in (1, 2, 3):
        ferma("le maglie sono una, due o tre")
    if maglie[0] > 4:
        ferma("la maglia larga sta sotto i 4 km: sopra servirebbe la convezione parametrizzata, che qui è spenta")
    if len(maglie) == 3 and not a.fine:
        ferma("con tre maglie serve anche il riquadro fine")
    fine = quattro(a.fine, "riquadro fine") if len(maglie) == 3 else None
    if riq[1] > 72 or riq[0] < 25:
        ferma("la fabbrica lavora tra 25 e 72 gradi nord")
    rr = rapporti(maglie)
    d, lat0, lon0, lat_c = domini(riq, maglie, rr, fine)
    adatta, base, rt, veri = passi(maglie, rr)
    costo = conto(d, veri)
    colonne = sum(k["nx"] * k["ny"] for k in d)
    if colonne > COLONNE_MAX:
        ferma(f"{colonne} colonne: oltre {COLONNE_MAX} la memoria non basta. Stringi il riquadro o allarga la maglia")
    ore, buone, inizi, minuti = pezzi(costo, a.giorni)
    d1, d2 = d[0]["riquadro"], d[min(1, len(d) - 1)]["riquadro"]
    ecmwf = [math.floor(d1[0] - 1), math.ceil(d1[1] + 1), math.floor(d1[2] - 1), math.ceil(d1[3] + 1)]
    dati = [math.floor(d2[0] * 10 - 2) / 10, math.ceil(d2[1] * 10 + 2) / 10, math.floor(d2[2] * 10 - 2) / 10, math.ceil(d2[3] * 10 + 2) / 10]
    wps_suo = not (d1[0] > WPS_TIRRENO[0] and d1[1] < WPS_TIRRENO[1] and d1[2] > WPS_TIRRENO[2] and d1[3] < WPS_TIRRENO[3])
    onde = math.ceil(len(inizi) / a.posti)
    scheda = {"nome": a.nome, "stato": "disegnata", "fatta": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
              "chiesto": {"riquadro": list(riq), "maglie_km": maglie, "fine": list(fine) if fine else None, "giorni": a.giorni},
              "domini": [{"maglia_km": k["dx"], "celle": [k["nx"], k["ny"]], "km": k["km"], "riquadro": k["riquadro"]} for k in d],
              "passo": {"adattivo": adatta, "secondi": [round(x, 2) for x in veri]},
              "pezzi": {"ore": ore, "avvio": AVVIO, "buone": buone, "inizi": inizi, "max_dom": len(d), "tardi": f"{len(d)}:{RITARDO}" if len(d) > 1 else "",
                        "domini_grib": {1: "1", 2: "2", 3: "2,3"}[len(d)]},
              "stima": {"minuti_per_ora": [round(x, 1) for x in costo], "minuti_a_pezzo": round(minuti), "lenta": round(minuti * LENTA),
                        "ore_macchina_al_giorno": round(len(inizi) * minuti / 60, 1), "colonne": colonne},
              "misura": None, "release": a.nome, "ogni_giorno": False}
    print(f"### {a.nome}: maglie {' / '.join(f'{m:g}' for m in maglie)} km\n")
    print("| Maglia | Celle | km | Sud | Nord | Ovest | Est | Passo (s) | Minuti per ora |\n|---|---|---|---|---|---|---|---|---|")
    for k, dom in enumerate(d):
        q = dom["riquadro"]
        print(f"| {dom['dx']:g} km | {dom['nx']} × {dom['ny']} | {dom['km'][0]} × {dom['km'][1]} | {q[0]} | {q[1]} | {q[2]} | {q[3]} | {veri[k]:g} | {costo[k]:.1f} |")
    print(f"\n- **{len(inizi)} posti** per {a.giorni} giorni: pezzi da {ore} ore ({buone} buone), da +{inizi[0]} a +{inizi[-1]}")
    print(f"- un pezzo dura circa {minuti / 60:.1f} ore, {minuti * LENTA / 60:.1f} sulla macchina lenta (tetto {TETTO_MIN / 60:.1f})")
    print(f"- in tutto {len(inizi) * minuti / 60:.0f} ore di macchina al giorno")
    print(f"- dati di WPS: {'ritaglio suo, da fare' if wps_suo else 'quelli del Tirreno bastano'}")
    if a.prova:
        return
    scrivi(cart, d, maglie, rr, lat0, lon0, lat_c, adatta, base, rt)
    f = lambda v: " ".join(f"{x:g}" for x in v)
    open(os.path.join(cart, "riquadro_ecmwf"), "w").write(f(ecmwf))
    open(os.path.join(cart, "riquadro_dati"), "w").write(f(dati))
    if wps_suo:
        open(os.path.join(cart, "dati_wps"), "w").write(f([d1[0] - .5, d1[1] + .5, d1[2] - .5, d1[3] + .5]))
    json.dump(scheda, open(os.path.join(cart, "scheda.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
