# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 6103 | 6.103 | 6.125 | 5.00 |
| d02 | 3000 | 5062 | 1.687 | 1.689 | 5.00 |
| d03 | 4800 | 2763 | 0.576 | 0.575 | 2.00 |

- Scrittura dei file: 29 s in tutto.
- Tempo di WRF misurato dal flusso: 6207 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 20.4 minuti di runner.**
- **Costante: 0.68 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-18_12:00:18 → 2026-12-18_17:00:00.
- d03 parte alle 2026-12-18_15:00:01: prima 9.9 minuti di runner per ora, dopo 36.0.
