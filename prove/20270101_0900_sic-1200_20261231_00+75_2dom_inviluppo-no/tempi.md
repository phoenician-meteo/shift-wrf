# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1590 | 15678 | 9.860 | 9.917 | 9.28 |
| d02 | 3681 | 12786 | 3.473 | 3.472 | 7.16 |

- Scrittura dei file: 205 s in tutto.
- Tempo di WRF misurato dal flusso: 15768 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.3 minuti di runner.**
- **Costante: 0.83 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_03:00:21 → 2027-01-03_16:00:00.
- d02 parte alle 2027-01-03_06:00:06: prima 2.4 minuti di runner per ora, dopo 35.8.
