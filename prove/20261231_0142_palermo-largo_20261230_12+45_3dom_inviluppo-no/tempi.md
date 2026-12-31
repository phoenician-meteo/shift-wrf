# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14286 | 10.204 | 10.243 | 7.00 |
| d02 | 4200 | 12325 | 2.935 | 2.939 | 7.00 |
| d03 | 9600 | 7688 | 0.801 | 0.800 | 4.00 |

- Scrittura dei file: 58 s in tutto.
- Tempo di WRF misurato dal flusso: 14461 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 34.1 minuti di runner.**
- **Costante: 1.14 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_09:00:18 → 2027-01-01_16:00:00.
- d03 parte alle 2027-01-01_12:00:01: prima 13.0 minuti di runner per ora, dopo 49.7.
