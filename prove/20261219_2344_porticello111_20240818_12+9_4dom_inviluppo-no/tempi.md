# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 601 | 1277 | 2.125 | 2.114 | 3.00 |
| d02 | 1803 | 820 | 0.455 | 0.454 | 3.00 |
| d03 | 13 | 30 | 2.293 | 2.293 | 0.01 |
| d04 | 41 | 16 | 0.395 | 0.359 | 0.01 |

- Scrittura dei file: 13 s in tutto.
- Tempo di WRF misurato dal flusso: 1283 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 7.0 minuti di runner.**
- **Costante: 0.08 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_21:00:18 → 2024-08-19_00:00:18.
- d03 parte alle 2024-08-19_00:00:01: prima 6.9 minuti di runner per ora, dopo 111.2.
- d04 parte alle 2024-08-19_00:00:00: prima 6.8 minuti di runner per ora, dopo 67.2.
