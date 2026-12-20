"""Segnalamenti, traghetti, schemi di traffico e zone da OpenStreetMap, in tessere 1°x1° per Shift.
Ingresso: un file OSM (pbf o xml) già filtrato con osmium tags-filter; la maschera del mare (mare_1min.npz).
Uscita: s_<TESSERA>.json.gz e segni.json (indice). Dati © OpenStreetMap contributors, ODbL.
Uso: python segni.py <file.osm.pbf> <mare_1min.npz> <cartella> [data] [fondali.json]"""
import sys, os, json, gzip, re, math, datetime
from collections import defaultdict
import numpy as np, osmium

MARE = None
MARINE = re.compile(r"marin|\bmare\b|\bsea\b|\bmar\b|\bmer\b|θαλ|deniz|more\b|morsk|submar|underwater|\bAMP\b|zona [abc]\b|zone [abc]\b", re.I)

def nome_t(lat, lon):
    return f"{'N' if lat >= 0 else 'S'}{abs(lat):02d}{'E' if lon >= 0 else 'W'}{abs(lon):03d}"

def in_mare(lat, lon):
    m = MARE
    r = int((m['n'] - lat) * 60); c = int((lon - m['w']) * 60)
    if r < 0 or c < 0 or r >= m['mask'].shape[0] or c >= m['mask'].shape[1]: return False
    return bool(m['mask'][r, c])

APERTO = None  # celle di 1' di mare con tutte le vicine di mare: almeno un primo dalla costa

def mare_aperto(rings):
    """Vero se dentro la zona c'è almeno una cella di mare aperto (le riserve a terra lungo la costa non ne hanno)."""
    from matplotlib.path import Path as MPath
    m = MARE
    outer = [r for r in rings if r]
    las = [q[0] for r in outer for q in r]; los = [q[1] for r in outer for q in r]
    r0 = max(0, int((m['n'] - max(las)) * 60)); r1 = min(APERTO.shape[0] - 1, int((m['n'] - min(las)) * 60))
    c0 = max(0, int((min(los) - m['w']) * 60)); c1 = min(APERTO.shape[1] - 1, int((max(los) - m['w']) * 60))
    if r1 < r0 or c1 < c0: return False
    sub = APERTO[r0:r1 + 1, c0:c1 + 1]
    rr, cc = np.nonzero(sub)
    if len(rr) == 0: return False
    lat = m['n'] - (rr + r0 + 0.5) / 60.0; lon = m['w'] + (cc + c0 + 0.5) / 60.0
    pts = np.stack([lon, lat], 1)
    dentro = np.zeros(len(pts), bool)
    for r in outer:
        dentro ^= MPath(np.array([[q[1], q[0]] for q in r])).contains_points(pts)
    return bool(dentro.any())

def tocca_mare(rings):
    for ring in rings:
        step = max(1, len(ring) // 200)
        for la, lo in ring[::step]:
            if in_mare(la, lo): return True
    return False

def r5(x): return round(x, 5)

LIGHT_KEEP = ('character', 'colour', 'period', 'range', 'height', 'group', 'sequence', 'category', 'visibility', 'sector_start', 'sector_end', 'orientation')

def props_seamark(t, st):
    """Proprietà utili per la scheda e per il simbolo, da un oggetto con seamark:type."""
    p = {}
    for k in ('name', 'seamark:name', 'ref', 'seamark:ref', 'operator', 'description', 'note', 'website', 'seamark:information', 'seamark:notice', 'source', 'start_date'):
        if k in t: p[k.split(':')[-1]] = t[k]
    pre = f'seamark:{st}:'
    for k, v in t.items():
        if k.startswith(pre):
            p[k[len(pre):]] = v
    # luci: seamark:light:* e seamark:light:N:*
    luci = defaultdict(dict)
    for k, v in t.items():
        if k.startswith('seamark:light:'):
            rest = k[len('seamark:light:'):].split(':')
            if len(rest) == 1: luci['0'][rest[0]] = v
            elif len(rest) == 2 and rest[0].isdigit(): luci[rest[0]][rest[1]] = v
    if luci:
        p['light'] = [dict((kk, vv) for kk, vv in d.items() if kk in LIGHT_KEEP) for _, d in sorted(luci.items(), key=lambda x: int(x[0]))]
    for k in ('seamark:topmark:shape', 'seamark:topmark:colour'):
        if k in t: p['top_' + k.split(':')[-1]] = t[k]
    return p

def kind_zona(t):
    st = t.get('seamark:type', '')
    if t.get('military') in ('danger_area', 'range') or st == 'military_area' or 'military' in t.get('seamark:restricted_area:category', ''):
        return 'MIL'
    if st == 'restricted_area': return 'RES'
    if st in ('separation_zone', 'separation_roundabout', 'inshore_traffic_zone', 'separation_lane', 'precautionary_area'): return 'TSS'
    if st in ('anchorage',): return 'ANC'
    if st in ('marine_farm',): return 'FRM'
    if t.get('boundary') == 'protected_area' or t.get('leisure') == 'nature_reserve' or st in ('protected_area',):
        testo = ' '.join(t.get(k, '') for k in ('name', 'protection_title', 'designation', 'name:en', 'description', 'protected_area'))
        if MARINE.search(testo) or t.get('protect_class') in ('4',) and MARINE.search(testo): return 'PRO'
        return 'PRO?'
    return None

def props_zona(t):
    p = {}
    for k in ('name', 'name:en', 'protection_title', 'designation', 'operator', 'description', 'note', 'website', 'protect_class',
              'seamark:name', 'seamark:restricted_area:category', 'seamark:restricted_area:restriction', 'military', 'access', 'boat',
              'fishing', 'start_date', 'source', 'seamark:type', 'seamark:information'):
        if k in t: p[k.replace('seamark:restricted_area:', '').replace('seamark:', '')] = t[k]
    return p

class H(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.pts, self.lines, self.areas = [], [], []
        self.n_pro_scartate = 0
        self.n_mil_scartate = 0
    def node(self, n):
        t = {k: v for k, v in n.tags}
        st = t.get('seamark:type')
        if not st or not n.location.valid(): return
        self.pts.append(('n' + str(n.id), st, r5(n.location.lat), r5(n.location.lon), props_seamark(t, st)))
    def way(self, w):
        t = {k: v for k, v in w.tags}
        st = t.get('seamark:type', '')
        closed = len(w.nodes) > 2 and w.nodes[0].ref == w.nodes[-1].ref
        k = None
        if t.get('route') == 'ferry': k = 'FER'
        elif st in ('separation_line', 'separation_boundary', 'separation_crossing') : k = 'TSL'
        elif st == 'separation_lane' and not closed: k = 'TSD'
        elif st in ('cable_submarine', 'pipeline_submarine'): k = 'CAB'
        elif st == 'recommended_track' or st == 'navigation_line' or st == 'fairway' and not closed: k = 'TRK'
        if not k:
            # oggetti puntuali disegnati come vie (porti, ancoraggi aperti…): un punto al centro
            if st and not closed and st not in ('coastline',):
                pass
            return
        try:
            pts = [(r5(nd.lat), r5(nd.lon)) for nd in w.nodes if nd.location.valid()]
        except Exception:
            return
        if len(pts) < 2: return
        p = {kk: t[kk] for kk in ('name', 'name:en', 'operator', 'ref', 'description', 'seamark:name', 'duration', 'orientation', 'seamark:separation_lane:orientation') if kk in t}
        self.lines.append(('w' + str(w.id), k, pts, p))
    def area(self, a):
        t = {k: v for k, v in a.tags}
        k = kind_zona(t)
        if not k: 
            st = t.get('seamark:type')
            # porti, marina e altri seamark come area: un punto al centro dell'anello esterno
            if st and st not in ('coastline',):
                try:
                    ring = [(nd.lat, nd.lon) for nd in next(iter(a.outer_rings()))]
                    la = sum(p[0] for p in ring) / len(ring); lo = sum(p[1] for p in ring) / len(ring)
                    self.pts.append((('aw' if a.from_way() else 'ar') + str(a.orig_id()), st, r5(la), r5(lo), props_seamark(t, st)))
                except Exception: pass
            return
        rings = []
        try:
            for outer in a.outer_rings():
                rings.append([(r5(nd.lat), r5(nd.lon)) for nd in outer])
                for inner in a.inner_rings(outer):
                    rings.append([(r5(nd.lat), r5(nd.lon)) for nd in inner] + [None])
        except Exception:
            return
        rings = [r for r in rings if r and len(r) >= 4]
        if not rings: return
        solo = [[q for q in r if q] for r in rings]
        if k == 'PRO?':
            # il nome non dice "marino": la teniamo solo se contiene del mare aperto (le riserve a terra lungo la costa no)
            if not tocca_mare(solo) or not mare_aperto(solo): self.n_pro_scartate += 1; return
            k = 'PRO'
        elif k == 'PRO' and not tocca_mare(solo):
            return
        elif k == 'MIL' and not t.get('seamark:type') and not mare_aperto(solo):
            # poligoni di tiro e zone militari a terra: fuori
            self.n_mil_scartate += 1; return
        out = []
        for r in rings:
            if r[-1] is None: out.append({'hole': 1, 'pts': r[:-1]})
            else: out.append({'pts': r})
        self.areas.append((('aw' if a.from_way() else 'ar') + str(a.orig_id()), k, out, props_zona(t)))

def tessere_bbox(coords):
    las = [c[0] for c in coords]; los = [c[1] for c in coords]
    for la in range(math.floor(min(las)), math.floor(max(las)) + 1):
        for lo in range(math.floor(min(los)), math.floor(max(los)) + 1):
            yield la, lo

def tessere_linea(coords):
    """Le tessere che la linea attraversa davvero (campionata ogni ~0,1°), non tutto il suo riquadro."""
    out = set()
    for (a, b), (c, d) in zip(coords, coords[1:]):
        n = max(1, int(max(abs(c - a), abs(d - b)) / 0.1))
        for k in range(n + 1):
            out.add((math.floor(a + (c - a) * k / n), math.floor(b + (d - b) * k / n)))
    if len(coords) == 1: out.add((math.floor(coords[0][0]), math.floor(coords[0][1])))
    return out

def main():
    global MARE
    src, maskf, out = sys.argv[1:4]
    data = sys.argv[4] if len(sys.argv) > 4 else datetime.date.today().isoformat()
    global APERTO
    z = np.load(maskf); MARE = dict(mask=z['mask'], n=int(z['n']), w=int(z['w']), s=int(z['s']), e=int(z['e']))
    mk = MARE['mask']; a = mk.copy()
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            a &= np.roll(np.roll(mk, dr, 0), dc, 1)
    APERTO = a
    os.makedirs(out, exist_ok=True)
    h = H(); h.apply_file(src, locations=True)
    T = defaultdict(lambda: {'pts': [], 'lines': [], 'areas': []})
    for (i, st, la, lo, p) in h.pts:
        T[(math.floor(la), math.floor(lo))]['pts'].append([i, st, la, lo, p])
    for (i, k, pts, p) in h.lines:
        for c in tessere_linea(pts): T[c]['lines'].append([i, k, [[a, b] for a, b in pts], p])
    for (i, k, rings, p) in h.areas:
        allp = [q for r in rings for q in r['pts']]
        for c in tessere_bbox(allp):
            T[c]['areas'].append([i, k, [{'hole': r.get('hole', 0), 'pts': [[a, b] for a, b in r['pts']]} for r in rings], p])
    # solo le tessere del Mediterraneo con del mare (quelle dei fondali): una release regge al più 1.000 file
    validi = None
    if len(sys.argv) > 5 and os.path.exists(sys.argv[5]):
        validi = set(json.load(open(sys.argv[5]))['tiles'].keys())
    indice = {}
    fuori = 0
    for (la, lo), d in sorted(T.items()):
        n = nome_t(la, lo)
        if validi is not None and n not in validi:
            fuori += 1; continue
        f = os.path.join(out, f's_{n}.json.gz')
        with gzip.open(f, 'wt', encoding='utf-8', compresslevel=9) as fh:
            json.dump({'v': 1, 'tile': n, 'date': data, **d}, fh, ensure_ascii=False, separators=(',', ':'))
        indice[n] = [os.path.getsize(f), len(d['pts']), len(d['lines']), len(d['areas'])]
    json.dump({'v': 1, 'source': '© OpenStreetMap contributors, ODbL (OpenSeaMap seamarks)', 'made': data, 'tiles': indice},
              open(os.path.join(out, 'segni.json'), 'w'), separators=(',', ':'))
    print(f'{fuori} tessere fuori dal Mediterraneo lasciate')
    print(f'{len(h.pts)} punti, {len(h.lines)} linee, {len(h.areas)} zone ({h.n_pro_scartate} aree protette e {h.n_mil_scartate} zone militari a terra scartate), {len(indice)} tessere, '
          f'{sum(v[0] for v in indice.values())/1e6:.1f} MB')

if __name__ == '__main__':
    main()
