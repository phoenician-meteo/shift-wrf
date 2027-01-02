# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1608 | 15693 | 9.759 | 9.812 | 9.38 |
| d02 | 3735 | 12695 | 3.399 | 3.397 | 7.26 |

- Scrittura dei file: 191 s in tutto.
- Tempo di WRF misurato dal flusso: 15788 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.0 minuti di runner.**
- **Costante: 0.82 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_15:00:21 → 2027-01-04_04:00:00.
- d02 parte alle 2027-01-03_18:00:06: prima 2.7 minuti di runner per ora, dopo 35.2.
