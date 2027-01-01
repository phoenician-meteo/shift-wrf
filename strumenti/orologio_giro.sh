#!/usr/bin/env bash
# Un giro dell'orologio (31/12): guarda l'ora e i lavori, lancia quello che manca. Lo chiama orologio.yml ogni 5 minuti,
# rileggendo questo file: una correzione vale dal giro dopo, senza fermare niente.
#   PROVA=si  stampa soltanto che cosa lancerebbe
set -u
R="$GITHUB_REPOSITORY"; ora=$(date -u +%-H); oggi=$(date -u +%Y%m%d); corsa="${oggi}_00"
fai() { echo "$(date -u +%H:%M) → $*"; [ "${PROVA:-no}" = si ] || "$@"; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
for p in 1 2; do gh api "repos/$R/actions/workflows/prova_wrf.yml/runs?per_page=100&page=$p" --jq '.workflow_runs[]|[.id,.status,(.conclusion//"-"),.run_attempt,.created_at,.updated_at,.display_title]|@tsv'; done > "$T/p.tsv" || exit 0
[ -s "$T/p.tsv" ] || exit 0
awk -F'\t' '$3!="failure" && $3!="cancelled"{print $7}' "$T/p.tsv" > "$T/l.txt"
gh api "repos/$R/actions/runs?status=in_progress&per_page=100" --jq '.workflow_runs[]|.path+"\t"+.display_title' > "$T/c.txt" || exit 0
gh api "repos/$R/actions/runs?status=queued&per_page=100" --jq '.workflow_runs[]|.path+"\t"+.display_title' >> "$T/c.txt" || exit 0
occ=$(grep -vc 'orologio.yml' "$T/c.txt"); occ=$((occ+1))
incorso() { grep -q "workflows/$1.yml" "$T/c.txt"; }
pronta() { local G ok t   # i dati ECMWF della corsa di oggi fino a +90
  for G in https://data.ecmwf.int/forecasts https://storage.googleapis.com/ecmwf-open-data; do
    ok=1; for t in sfc pl; do curl -sfI -m 30 -o /dev/null "$G/$oggi/00z/ifs/0p1/oper/${oggi}000000-90h-oper-fc-$t.index" || ok=0; done; [ $ok = 1 ] && return 0; done; return 1; }

# 1. La Sicilia, appena ECMWF è pronto (di solito verso le 09:35 UTC)
# dal 2/1/2027 a 1,2 km (sic-1200, ultimo pezzo +75); la corsa del primo gennaio era già partita a 1 km (sicilia-b, +78)
sic=no; grep -qE "Prova WRF · (sic-1200 · corsa $corsa \+75|sicilia-b · corsa $corsa \+78) " "$T/l.txt" && sic=si
if [ $sic = no ] && [ "$ora" -ge 8 ] && ! incorso phoenician_largo && pronta; then
  fai gh workflow run phoenician_largo.yml -R "$R" --ref main -f corsa="$corsa"
fi

# 2. Le altre aree accese (aree/<area>/scheda.json, "ogni_giorno": true), dopo la Sicilia, un pezzo per ogni posto libero.
#    Dalle 18 UTC si lasciano otto posti al Kothon della sera.
if [ $sic = si ]; then
  python3 strumenti/pezzi_da_lanciare.py "$corsa" "$T/l.txt" > "$T/m.txt"
  tetto=19; [ "$ora" -ge 18 ] && tetto=12; posti=$((tetto - occ))
  echo "$(date -u +%H:%M) $occ lavori in corso, posti $posti, pezzi da lanciare $(wc -l < "$T/m.txt")"
  while read -r a c i o md td dg av; do
    [ "$posti" -gt 0 ] || break
    fai gh workflow run prova_wrf.yml -R "$R" --ref main -f area="$a" -f corsa="$c" -f inizio="$i" -f ore="$o" -f max_dom="$md" -f tardi="$td" \
      -f rilievo=copdem+default -f inviluppo=no -f costa=si -f grib=si -f domini_grib="$dg" -f avvio_grib="$av" -f macchina=github-arm < /dev/null
    posti=$((posti-1)); sleep 3
  done < "$T/m.txt"
else echo "$(date -u +%H:%M) $occ lavori in corso; la Sicilia di oggi non è ancora tutta lanciata"; fi

# 3. Un pezzo di ogni giorno fallito si ripete una volta. Serve anche quando GitHub perde la macchina: il 30/12 «Ripeti pezzo» non era scattato.
aree="sic-1200 sicilia-b tirreno-sud-palermo palermo-largo $(python3 -c "
import sys; sys.path.insert(0,'strumenti'); import pezzi_da_lanciare as p; print(' '.join(x['nome'] for x in p.accese()))")"
limite=$(date -u -d '20 hours ago' +%Y-%m-%dT%H:%M:%SZ); fermo=$(date -u -d '8 minutes ago' +%Y-%m-%dT%H:%M:%SZ)
while IFS=$'\t' read -r id st co ten cr ag tit; do
  [ "$co" = failure ] && [ "$ten" = 1 ] && [[ "$cr" > "$limite" ]] && [[ "$ag" < "$fermo" ]] || continue
  a=$(echo "$tit" | sed -n 's/^Prova WRF · \([^ ]*\) · .*/\1/p'); [[ " $aree " == *" $a "* ]] || continue; [[ "$tit" == *variante* || "$tit" == *"sic-1200 · corsa 20261231"* ]] && continue
  echo "fallito: $tit"; fai gh api -X POST "repos/$R/actions/runs/$id/rerun-failed-jobs" < /dev/null || true
done < "$T/p.tsv"

# 4. Le onde, se l'ultimo giro riuscito ha più di 7 ore
u=$(gh api "repos/$R/actions/workflows/onde_cmems.yml/runs?per_page=5" --jq '[.workflow_runs[]|select(.status!="completed" or .conclusion=="success")|.created_at]|first // "2000-01-01T00:00:00Z"')
[[ "$u" < "$(date -u -d '7 hours ago' +%Y-%m-%dT%H:%M:%SZ)" ]] && fai gh workflow run onde_cmems.yml -R "$R" --ref main

# 5. Le prove in fila, solo di notte (dalle 16 alle 8 UTC)
if { [ "$ora" -ge 16 ] || [ "$ora" -lt 7 ]; } && ! incorso fila_prove; then
  manca=no; while read -r ramo a c i o; do case "$ramo" in ''|\#*) continue ;; esac; grep -qF "Prova WRF · $a · corsa $c +$i · $o h" <(cut -f7 "$T/p.tsv") || manca=si; done < prove_in_fila/fila.txt
  [ $manca = si ] && fai gh workflow run fila_prove.yml -R "$R" --ref main
fi
exit 0
