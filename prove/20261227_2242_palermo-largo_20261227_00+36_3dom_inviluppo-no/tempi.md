# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 7043 | 7.043 | 7.067 | 5.00 |
| d02 | 3000 | 5788 | 1.929 | 1.931 | 5.00 |
| d03 | 4800 | 3047 | 0.635 | 0.633 | 2.00 |

- Scrittura dei file: 37 s in tutto.
- Tempo di WRF misurato dal flusso: 7177 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.6 minuti di runner.**
- **Costante: 0.79 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-28_12:00:18 → 2026-12-28_17:00:00.
- d03 parte alle 2026-12-28_15:00:01: prima 11.7 minuti di runner per ora, dopo 41.1.
