# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11069 | 7.907 | 7.937 | 7.00 |
| d02 | 4200 | 9533 | 2.270 | 2.273 | 7.00 |
| d03 | 9600 | 5912 | 0.616 | 0.615 | 4.00 |

- Scrittura dei file: 47 s in tutto.
- Tempo di WRF misurato dal flusso: 11178 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.5 minuti di runner.**
- **Costante: 0.88 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_09:00:18 → 2026-12-20_16:00:00.
- d03 parte alle 2026-12-20_12:00:01: prima 10.0 minuti di runner per ora, dopo 38.6.
