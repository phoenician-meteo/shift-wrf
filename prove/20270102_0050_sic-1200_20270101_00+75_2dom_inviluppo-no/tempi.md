# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1582 | 14411 | 9.109 | 9.161 | 9.23 |
| d02 | 3653 | 11636 | 3.185 | 3.184 | 7.10 |

- Scrittura dei file: 183 s in tutto.
- Tempo di WRF misurato dal flusso: 14502 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.2 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-04_03:00:21 → 2027-01-04_16:00:00.
- d02 parte alle 2027-01-04_06:00:06: prima 2.3 minuti di runner per ora, dopo 33.1.
