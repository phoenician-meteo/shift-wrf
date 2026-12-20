# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1800 | 14003 | 7.779 | 7.805 | 9.00 |
| d02 | 5400 | 12388 | 2.294 | 2.297 | 9.00 |
| d03 | 6000 | 8861 | 1.477 | 1.476 | 2.50 |
| d04 | 24000 | 4490 | 0.187 | 0.187 | 2.50 |

- Scrittura dei file: 70 s in tutto.
- Tempo di WRF misurato dal flusso: 14103 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.0 minuti di runner.**
- **Costante: 0.41 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_18:00:18 → 2024-08-19_03:00:00.
- d03 parte alle 2024-08-19_00:00:01: prima 8.7 minuti di runner per ora, dopo 60.3.
- d04 parte alle 2024-08-19_00:00:00: prima 8.7 minuti di runner per ora, dopo 60.2.
