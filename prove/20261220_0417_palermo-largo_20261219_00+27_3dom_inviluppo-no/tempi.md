# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 7645 | 5.461 | 5.481 | 7.00 |
| d02 | 4200 | 6616 | 1.575 | 1.577 | 7.00 |
| d03 | 9600 | 4075 | 0.425 | 0.424 | 4.00 |

- Scrittura dei file: 36 s in tutto.
- Tempo di WRF misurato dal flusso: 7739 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 18.3 minuti di runner.**
- **Costante: 0.61 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_03:00:18 → 2026-12-20_10:00:00.
- d03 parte alle 2026-12-20_06:00:01: prima 6.8 minuti di runner per ora, dopo 26.7.
