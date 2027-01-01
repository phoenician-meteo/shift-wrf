# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 11561 | 8.621 | 8.675 | 6.71 |
| d02 | 2802 | 9036 | 3.225 | 3.218 | 4.67 |

- Scrittura dei file: 153 s in tutto.
- Tempo di WRF misurato dal flusso: 11652 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.9 minuti di runner.**
- **Costante: 0.66 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_12:00:18 → 2027-01-03_22:00:00.
- d02 parte alle 2027-01-03_15:00:06: prima 3.8 minuti di runner per ora, dopo 39.4.
