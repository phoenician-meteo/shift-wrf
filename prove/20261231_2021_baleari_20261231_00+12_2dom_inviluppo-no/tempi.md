# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2642 | 14504 | 5.490 | 5.507 | 15.41 |
| d02 | 6843 | 11406 | 1.667 | 1.665 | 13.31 |

- Scrittura dei file: 192 s in tutto.
- Tempo di WRF misurato dal flusso: 14593 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 15.7 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_12:00:21 → 2027-01-01_10:00:00.
- d02 parte alle 2026-12-31_15:00:06: prima 1.8 minuti di runner per ora, dopo 17.9.
