# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2600 | 19820 | 7.623 | 7.620 | 13.00 |
| d02 | 7800 | 14911 | 1.912 | 1.911 | 13.00 |

- Scrittura dei file: 149 s in tutto.
- Tempo di WRF misurato dal flusso: 19996 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.4 minuti di runner.**
- **Costante: 1.66 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-13_03:00:18 → 2026-12-13_16:00:00.
