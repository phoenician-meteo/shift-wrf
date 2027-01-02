# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1573 | 17152 | 10.904 | 10.967 | 9.18 |
| d02 | 3634 | 13995 | 3.851 | 3.849 | 7.07 |

- Scrittura dei file: 210 s in tutto.
- Tempo di WRF misurato dal flusso: 17246 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 31.3 minuti di runner.**
- **Costante: 0.92 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_00:00:21 → 2027-01-03_13:00:00.
- d02 parte alle 2027-01-03_03:00:06: prima 2.7 minuti di runner per ora, dopo 39.7.
