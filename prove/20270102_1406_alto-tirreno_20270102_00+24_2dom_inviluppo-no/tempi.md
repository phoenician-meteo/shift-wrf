# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1367 | 15124 | 11.064 | 11.136 | 6.83 |
| d02 | 2839 | 12127 | 4.272 | 4.268 | 4.73 |

- Scrittura dei file: 172 s in tutto.
- Tempo di WRF misurato dal flusso: 15220 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 37.1 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_00:00:18 → 2027-01-03_10:00:00.
- d02 parte alle 2027-01-03_03:00:05: prima 3.9 minuti di runner per ora, dopo 51.5.
