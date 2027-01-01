# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1328 | 19707 | 14.839 | 14.941 | 6.64 |
| d02 | 2765 | 15980 | 5.780 | 5.770 | 4.61 |

- Scrittura dei file: 217 s in tutto.
- Tempo di WRF misurato dal flusso: 19801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 49.8 minuti di runner.**
- **Costante: 0.88 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_06:00:18 → 2027-01-03_15:54:13.
- d02 parte alle 2027-01-03_09:00:06: prima 5.1 minuti di runner per ora, dopo 68.8.
