# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 4389 | 4.389 | 4.404 | 5.00 |
| d02 | 3000 | 3659 | 1.220 | 1.221 | 5.00 |
| d03 | 4800 | 1971 | 0.411 | 0.410 | 2.00 |

- Scrittura dei file: 23 s in tutto.
- Tempo di WRF misurato dal flusso: 4479 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 14.7 minuti di runner.**
- **Costante: 0.49 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-29_12:00:18 → 2026-12-29_17:00:00.
- d03 parte alle 2026-12-29_15:00:01: prima 7.2 minuti di runner per ora, dopo 25.8.
