# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2952 | 17288 | 5.856 | 5.873 | 14.76 |
| d02 | 7617 | 13312 | 1.748 | 1.746 | 12.70 |

- Scrittura dei file: 198 s in tutto.
- Tempo di WRF misurato dal flusso: 17382 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.6 minuti di runner.**
- **Costante: 0.94 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-30_12:00:18 → 2026-12-31_10:00:00.
- d02 parte alle 2026-12-30_15:00:06: prima 2.7 minuti di runner per ora, dopo 22.2.
