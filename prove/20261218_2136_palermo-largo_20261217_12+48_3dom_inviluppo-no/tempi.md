# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 5406 | 5.406 | 5.424 | 5.00 |
| d02 | 3000 | 4456 | 1.485 | 1.487 | 5.00 |
| d03 | 4800 | 2370 | 0.494 | 0.493 | 2.00 |

- Scrittura dei file: 27 s in tutto.
- Tempo di WRF misurato dal flusso: 5507 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 18.1 minuti di runner.**
- **Costante: 0.60 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-19_12:00:18 → 2026-12-19_17:00:00.
- d03 parte alle 2026-12-19_15:00:01: prima 9.0 minuti di runner per ora, dopo 31.5.
