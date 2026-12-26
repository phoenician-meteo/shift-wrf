# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11658 | 8.327 | 8.364 | 7.00 |
| d02 | 4200 | 10125 | 2.411 | 2.415 | 7.00 |
| d03 | 9600 | 6420 | 0.669 | 0.668 | 4.00 |

- Scrittura dei file: 46 s in tutto.
- Tempo di WRF misurato dal flusso: 11810 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 27.9 minuti di runner.**
- **Costante: 0.93 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-27_06:00:18 → 2026-12-27_13:00:00.
- d03 parte alle 2026-12-27_09:00:01: prima 9.7 minuti di runner per ora, dopo 41.3.
