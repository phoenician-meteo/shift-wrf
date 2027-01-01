# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1385 | 18559 | 13.400 | 13.484 | 6.92 |
| d02 | 2944 | 14874 | 5.052 | 5.040 | 4.91 |

- Scrittura dei file: 206 s in tutto.
- Tempo di WRF misurato dal flusso: 18655 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 44.9 minuti di runner.**
- **Costante: 0.79 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_12:00:18 → 2027-01-03_22:00:00.
- d02 parte alle 2027-01-03_15:00:06: prima 5.5 minuti di runner per ora, dopo 60.7.
