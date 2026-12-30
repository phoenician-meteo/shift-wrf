# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 17339 | 12.930 | 13.017 | 6.71 |
| d02 | 2802 | 13908 | 4.964 | 4.960 | 4.67 |

- Scrittura dei file: 211 s in tutto.
- Tempo di WRF misurato dal flusso: 17436 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 43.4 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_00:00:18 → 2027-01-01_10:00:00.
- d02 parte alle 2027-01-01_03:00:06: prima 4.1 minuti di runner per ora, dopo 59.8.
