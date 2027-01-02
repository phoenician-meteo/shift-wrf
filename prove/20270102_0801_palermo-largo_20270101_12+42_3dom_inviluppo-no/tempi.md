# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12381 | 8.843 | 8.882 | 7.00 |
| d02 | 4200 | 10713 | 2.551 | 2.555 | 7.00 |
| d03 | 9600 | 6784 | 0.707 | 0.706 | 4.00 |

- Scrittura dei file: 48 s in tutto.
- Tempo di WRF misurato dal flusso: 12533 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.6 minuti di runner.**
- **Costante: 0.99 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_06:00:18 → 2027-01-03_13:00:00.
- d03 parte alle 2027-01-03_09:00:01: prima 10.9 minuti di runner per ora, dopo 43.4.
