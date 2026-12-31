# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1368 | 19576 | 14.310 | 14.405 | 6.84 |
| d02 | 2891 | 15920 | 5.507 | 5.503 | 4.82 |

- Scrittura dei file: 223 s in tutto.
- Tempo di WRF misurato dal flusso: 19671 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 48.0 minuti di runner.**
- **Costante: 0.85 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_00:00:18 → 2027-01-03_10:00:00.
- d02 parte alle 2027-01-03_03:00:06: prima 4.4 minuti di runner per ora, dopo 65.8.
