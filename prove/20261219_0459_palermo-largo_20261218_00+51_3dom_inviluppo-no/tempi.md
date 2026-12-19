# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 8261 | 5.901 | 5.925 | 7.00 |
| d02 | 4200 | 7194 | 1.713 | 1.716 | 7.00 |
| d03 | 9600 | 4508 | 0.470 | 0.469 | 4.00 |

- Scrittura dei file: 38 s in tutto.
- Tempo di WRF misurato dal flusso: 8356 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.8 minuti di runner.**
- **Costante: 0.66 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_03:00:18 → 2026-12-20_10:00:00.
- d03 parte alle 2026-12-20_06:00:01: prima 6.9 minuti di runner per ora, dopo 29.2.
