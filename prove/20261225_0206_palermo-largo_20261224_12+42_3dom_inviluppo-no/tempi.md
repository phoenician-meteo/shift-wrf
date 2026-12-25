# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 8105 | 5.789 | 5.812 | 7.00 |
| d02 | 4200 | 7021 | 1.672 | 1.674 | 7.00 |
| d03 | 9600 | 4392 | 0.457 | 0.457 | 4.00 |

- Scrittura dei file: 35 s in tutto.
- Tempo di WRF misurato dal flusso: 8194 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.4 minuti di runner.**
- **Costante: 0.65 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_06:00:18 → 2026-12-26_13:00:00.
- d03 parte alle 2026-12-26_09:00:01: prima 7.6 minuti di runner per ora, dopo 28.1.
