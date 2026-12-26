# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12421 | 8.872 | 8.904 | 7.00 |
| d02 | 4200 | 10651 | 2.536 | 2.539 | 7.00 |
| d03 | 9600 | 6404 | 0.667 | 0.666 | 4.00 |

- Scrittura dei file: 55 s in tutto.
- Tempo di WRF misurato dal flusso: 12554 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.7 minuti di runner.**
- **Costante: 0.99 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-28_09:00:18 → 2026-12-28_16:00:00.
- d03 parte alle 2026-12-28_12:00:01: prima 11.7 minuti di runner per ora, dopo 42.9.
