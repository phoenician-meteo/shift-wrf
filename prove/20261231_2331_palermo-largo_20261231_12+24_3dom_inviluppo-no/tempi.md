# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 6500 | 6.500 | 6.525 | 5.00 |
| d02 | 3000 | 5373 | 1.791 | 1.793 | 5.00 |
| d03 | 4800 | 2893 | 0.603 | 0.602 | 2.00 |

- Scrittura dei file: 31 s in tutto.
- Tempo di WRF misurato dal flusso: 6652 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 21.7 minuti di runner.**
- **Costante: 0.73 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:18 → 2027-01-01_17:00:00.
- d03 parte alle 2027-01-01_15:00:01: prima 10.7 minuti di runner per ora, dopo 38.0.
