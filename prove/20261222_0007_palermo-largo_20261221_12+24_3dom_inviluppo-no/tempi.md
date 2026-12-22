# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 8242 | 8.242 | 8.277 | 5.00 |
| d02 | 3000 | 6849 | 2.283 | 2.286 | 5.00 |
| d03 | 4800 | 3785 | 0.789 | 0.787 | 2.00 |

- Scrittura dei file: 40 s in tutto.
- Tempo di WRF misurato dal flusso: 8374 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 27.6 minuti di runner.**
- **Costante: 0.92 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-22_12:00:18 → 2026-12-22_17:00:00.
- d03 parte alle 2026-12-22_15:00:01: prima 13.1 minuti di runner per ora, dopo 49.0.
