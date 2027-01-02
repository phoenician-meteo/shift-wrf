# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 12683 | 9.458 | 9.517 | 6.71 |
| d02 | 2802 | 9916 | 3.539 | 3.531 | 4.67 |

- Scrittura dei file: 157 s in tutto.
- Tempo di WRF misurato dal flusso: 12778 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 31.7 minuti di runner.**
- **Costante: 0.72 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-04_12:00:18 → 2027-01-04_22:00:00.
- d02 parte alle 2027-01-04_15:00:06: prima 4.0 minuti di runner per ora, dopo 43.3.
