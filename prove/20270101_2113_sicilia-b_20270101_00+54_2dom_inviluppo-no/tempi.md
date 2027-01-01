# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1321 | 19694 | 14.908 | 15.011 | 6.61 |
| d02 | 2746 | 15976 | 5.818 | 5.808 | 4.58 |

- Scrittura dei file: 218 s in tutto.
- Tempo di WRF misurato dal flusso: 19801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 50.0 minuti di runner.**
- **Costante: 0.88 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_06:00:18 → 2027-01-03_15:51:10.
- d02 parte alle 2027-01-03_09:00:06: prima 5.1 minuti di runner per ora, dopo 69.3.
