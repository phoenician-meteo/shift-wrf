# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 6877 | 6.877 | 6.902 | 5.00 |
| d02 | 3000 | 5715 | 1.905 | 1.907 | 5.00 |
| d03 | 4800 | 3128 | 0.652 | 0.650 | 2.00 |

- Scrittura dei file: 34 s in tutto.
- Tempo di WRF misurato dal flusso: 7001 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.0 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-13_12:00:18 → 2026-12-13_17:00:00.
- d03 parte alle 2026-12-13_15:00:01: prima 10.9 minuti di runner per ora, dopo 40.9.
