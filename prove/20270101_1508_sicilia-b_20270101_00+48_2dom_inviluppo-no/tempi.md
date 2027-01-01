# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1346 | 18698 | 13.892 | 13.985 | 6.73 |
| d02 | 2822 | 15124 | 5.359 | 5.355 | 4.70 |

- Scrittura dei file: 217 s in tutto.
- Tempo di WRF misurato dal flusso: 18794 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 46.6 minuti di runner.**
- **Costante: 0.82 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_00:00:18 → 2027-01-03_10:00:00.
- d02 parte alle 2027-01-03_03:00:06: prima 4.5 minuti di runner per ora, dopo 64.2.
