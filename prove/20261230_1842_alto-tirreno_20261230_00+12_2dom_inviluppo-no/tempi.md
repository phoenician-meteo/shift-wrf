# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1346 | 12108 | 8.996 | 9.052 | 6.73 |
| d02 | 2823 | 9550 | 3.383 | 3.376 | 4.71 |

- Scrittura dei file: 159 s in tutto.
- Tempo di WRF misurato dal flusso: 12199 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 30.2 minuti di runner.**
- **Costante: 0.68 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-30_12:00:18 → 2026-12-30_22:00:00.
- d02 parte alle 2026-12-30_15:00:06: prima 3.7 minuti di runner per ora, dopo 41.2.
