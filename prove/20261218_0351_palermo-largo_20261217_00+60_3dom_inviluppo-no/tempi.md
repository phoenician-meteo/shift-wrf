# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 4272 | 4.272 | 4.287 | 5.00 |
| d02 | 3000 | 3543 | 1.181 | 1.183 | 5.00 |
| d03 | 4800 | 1928 | 0.402 | 0.401 | 2.00 |

- Scrittura dei file: 23 s in tutto.
- Tempo di WRF misurato dal flusso: 4360 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 14.3 minuti di runner.**
- **Costante: 0.48 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-19_12:00:18 → 2026-12-19_17:00:00.
- d03 parte alle 2026-12-19_15:00:01: prima 7.1 minuti di runner per ora, dopo 25.0.
