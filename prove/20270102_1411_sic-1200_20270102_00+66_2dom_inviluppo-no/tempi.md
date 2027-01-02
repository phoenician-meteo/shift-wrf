# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1563 | 15481 | 9.905 | 9.962 | 9.12 |
| d02 | 3604 | 12515 | 3.473 | 3.471 | 7.01 |

- Scrittura dei file: 196 s in tutto.
- Tempo di WRF misurato dal flusso: 15576 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.5 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-04_18:00:21 → 2027-01-05_07:00:00.
- d02 parte alle 2027-01-04_21:00:06: prima 2.8 minuti di runner per ora, dopo 36.0.
