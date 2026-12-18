# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12184 | 8.703 | 8.732 | 7.00 |
| d02 | 4200 | 10419 | 2.481 | 2.484 | 7.00 |
| d03 | 9600 | 6147 | 0.640 | 0.640 | 4.00 |

- Scrittura dei file: 56 s in tutto.
- Tempo di WRF misurato dal flusso: 12318 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.1 minuti di runner.**
- **Costante: 0.97 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-19_09:00:18 → 2026-12-19_16:00:00.
- d03 parte alle 2026-12-19_12:00:01: prima 12.1 minuti di runner per ora, dopo 41.6.
