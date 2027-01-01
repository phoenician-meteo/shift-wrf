# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1431 | 19458 | 13.597 | 13.682 | 7.16 |
| d02 | 3072 | 15684 | 5.106 | 5.101 | 5.12 |

- Scrittura dei file: 205 s in tutto.
- Tempo di WRF misurato dal flusso: 19554 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 45.6 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-04_00:00:18 → 2027-01-04_10:00:00.
- d02 parte alle 2027-01-04_03:00:06: prima 4.4 minuti di runner per ora, dopo 61.4.
