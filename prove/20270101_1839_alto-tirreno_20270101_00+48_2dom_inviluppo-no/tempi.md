# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1375 | 15952 | 11.602 | 11.677 | 6.88 |
| d02 | 2910 | 12878 | 4.425 | 4.422 | 4.85 |

- Scrittura dei file: 175 s in tutto.
- Tempo di WRF misurato dal flusso: 16048 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 38.9 minuti di runner.**
- **Costante: 0.88 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_00:00:18 → 2027-01-03_10:00:00.
- d02 parte alle 2027-01-03_03:00:06: prima 4.0 minuti di runner per ora, dopo 53.0.
