# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 4526 | 4.526 | 4.542 | 5.00 |
| d02 | 3000 | 3767 | 1.256 | 1.257 | 5.00 |
| d03 | 4800 | 2053 | 0.428 | 0.427 | 2.00 |

- Scrittura dei file: 24 s in tutto.
- Tempo di WRF misurato dal flusso: 4620 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 15.1 minuti di runner.**
- **Costante: 0.51 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-18_12:00:18 → 2026-12-18_17:00:00.
- d03 parte alle 2026-12-18_15:00:01: prima 7.4 minuti di runner per ora, dopo 26.5.
