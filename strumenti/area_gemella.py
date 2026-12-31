"""Prova gemella delle maglie (F118 di Fable, 30/12): dalla stessa area due copie che cambiano solo la maglia.

    python strumenti/area_gemella.py MADRE NOME MAGLIA_FINE_KM [--aree aree]

Il dominio fine della copia ha gli stessi bordi di quello della madre, entro una cella; il padre ha lo stesso margine
intorno, entro una cella sua; rapporto 3. Le impostazioni sono quelle di ogni giorno (modello di alto-tirreno).
Il rilievo e la costa sono quelli della madre (file `dati`); i GRIB vanno nella release «gemelle».
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import area_nuova as F


def main():
    madre, nome, dx2 = sys.argv[1], sys.argv[2], float(sys.argv[3])
    aree = sys.argv[sys.argv.index("--aree") + 1] if "--aree" in sys.argv else os.path.join(os.path.dirname(F.QUI), "aree")
    t = open(os.path.join(aree, madre, "namelist.wps.modello")).read()
    num = lambda c: [float(x) for x in re.search(rf"(?m)^\s*{c}\s*=(.*)$", t).group(1).split(",") if x.strip()]
    we, sn, ip, jp, rat = num("e_we"), num("e_sn"), num("i_parent_start"), num("j_parent_start"), num("parent_grid_ratio")
    lat, lon, lat0, dx1 = num("ref_lat")[0], num("ref_lon")[0], num("truelat1")[0], num("dx")[0] / 1000
    asse = lambda n1, n2, s, r: ((s - 1) * dx1, n2 / r * dx1, (n1 - (s - 1) - n2 / r) * dx1)   # margine, fine, margine (km)
    X, Y = asse(we[0] - 1, we[1] - 1, ip[1], rat[1]), asse(sn[0] - 1, sn[1] - 1, jp[1], rat[1])
    p = 3 * dx2                                            # la maglia del padre nuovo

    def nuovo(v):
        a, f, b = (max(1, round(k / p)) for k in v)
        # centro del dominio fine rispetto al centro del padre: vecchio e nuovo
        vecchio, qui = (v[0] - v[2]) / 2, (a - b) * p / 2
        return a, f, b, vecchio - qui
    ax, fx, bx, sx = nuovo(X)
    ay, fy, by, sy = nuovo(Y)
    lon_c = lon + sx / F.km_lon(lat0)
    lat_c = F.lat_merc(F.y_merc(lat, lat0) + sy, lat0)
    maglie = [p, dx2]
    d = [{"nx": ax + fx + bx, "ny": ay + fy + by, "i": 1, "j": 1, "dx": p},
         {"nx": 3 * fx, "ny": 3 * fy, "i": ax + 1, "j": ay + 1, "dx": dx2}]
    adatta, base, rt, veri = F.passi(maglie, [1, 3])
    cart = os.path.join(os.path.abspath(aree), nome)
    F.scrivi(cart, d, maglie, [1, 3], lat0, round(lon_c, 5), round(lat_c, 5), adatta, base, rt)
    # rilievo, costa e riquadro ECMWF: quelli della madre (che a sua volta puo' prenderli da un'altra area)
    def della_madre(f):
        q = os.path.join(aree, madre, f)
        return open(q).read().strip() if os.path.exists(q) else ""
    for f, testo in (("dati", della_madre("dati") or madre), ("release", "gemelle"), ("riquadro_ecmwf", della_madre("riquadro_ecmwf"))):
        if testo:
            open(os.path.join(cart, f), "w").write(testo)
    costo = F.conto(d, veri)
    print(f"{nome}: padre {d[0]['nx']} × {d[0]['ny']} a {p:g} km, fine {d[1]['nx']} × {d[1]['ny']} a {dx2:g} km "
          f"({d[1]['nx'] * dx2:.1f} × {d[1]['ny'] * dx2:.1f} km, madre {X[1]:.1f} × {Y[1]:.1f}); passo {veri}; "
          f"12 ore in {costo[0] * 12 + costo[1] * 9:.0f} minuti")


if __name__ == "__main__":
    main()
