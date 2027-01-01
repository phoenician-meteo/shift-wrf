# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1733 | 18619 | 10.744 | 10.797 | 8.66 |
| d02 | 3757 | 14890 | 3.963 | 3.958 | 6.26 |

- Scrittura dei file: 168 s in tutto.
- Tempo di WRF misurato dal flusso: 18715 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 36.0 minuti di runner.**
- **Costante: 0.82 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:18 → 2027-01-01_22:00:00.
- d02 parte alle 2027-01-01_15:00:04: prima 4.1 minuti di runner per ora, dopo 46.1.
