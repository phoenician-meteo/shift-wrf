# sicilia-nord: il 1 km largo allungato fino alle Eolie (preparata il 24/12; prova del 27/12, NON nella previsione di ogni giorno)

Giano 24/12: "faremo la 2, ma non ora. Intanto prepara ma non aggiorniamo niente".

- Come `sicilia-no` (Mercatore, 3 km → 1 km), con il 1 km da circa 11,98 a 15,44 E (Egadi → Stromboli)
  e da 37,6 a circa 38,98 N. 1 km 304 × 163 (prima 190 × 145), 3 km 142 × 100 (prima 124 × 100),
  centro del 3 km spostato a 13,33 E per tenere fermo il bordo ovest (i_parent_start e j_parent_start uguali).
- Calcolo: 1 km circa 1,8 volte `sicilia-no`. Un pezzo da 12 ore oggi dura 5 h 10-5 h 40: con quest'area
  ne servirebbero circa 9-10. Prima di accenderla: prova con `aree/varianti/passo_adattivo.txt`.
- Da fare prima della prova: i dati fissi (dem.yml con area sicilia-nord), poi una "Prova WRF" da 12 ore con e senza
  passo adattivo, confronto dei tempi, poi il numero e la lunghezza dei pezzi di `phoenician_largo.yml`.

27/12 (Giano: «allora vai»): dati fissi propri (dem.yml, area sicilia-nord, riquadro 37.35 39.25 11.75 15.75: copdem_sicilia
non arriva a Marettimo), poi una Prova WRF sui runner ARM (corsa 20261227_00, +33, 9 ore, variante arm = solo il nome dei
GRIB, così non entra nelle pagine). Con ARM un pezzo di sicilia-no da 12 ore dura ~2 h 40: qui ci si aspetta ~1,8 volte.
Risultato della prova (28/12, notte): riuscita. WRF 12.754 s per 9 ore (23,6 min per ora di previsione) contro ~13,3 di
sicilia-no su ARM: 1,78 volte. Un pezzo da 12 ore ~4 h 45 (tetto di WRF 5 h 15): ci sta, con poco margine; con il passo
adattivo ~4 h 15. Cinque pezzi al giorno ~24 ore di runner contro ~13,5 di oggi. Stromboli a ~14 km dal bordo est del 1 km.
