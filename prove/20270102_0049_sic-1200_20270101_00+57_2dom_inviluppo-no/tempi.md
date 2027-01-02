# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1594 | 14808 | 9.290 | 9.341 | 9.30 |
| d02 | 3695 | 11966 | 3.239 | 3.233 | 7.18 |

- Scrittura dei file: 191 s in tutto.
- Tempo di WRF misurato dal flusso: 14900 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.7 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_09:00:21 → 2027-01-03_22:00:00.
- d02 parte alle 2027-01-03_12:00:06: prima 2.8 minuti di runner per ora, dopo 33.5.
