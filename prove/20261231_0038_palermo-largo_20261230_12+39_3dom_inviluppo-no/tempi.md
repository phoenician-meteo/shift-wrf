# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10257 | 7.326 | 7.358 | 7.00 |
| d02 | 4200 | 8881 | 2.114 | 2.118 | 7.00 |
| d03 | 9600 | 5580 | 0.581 | 0.581 | 4.00 |

- Scrittura dei file: 43 s in tutto.
- Tempo di WRF misurato dal flusso: 10357 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.5 minuti di runner.**
- **Costante: 0.82 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_03:00:18 → 2027-01-01_10:00:00.
- d03 parte alle 2027-01-01_06:00:01: prima 8.8 minuti di runner per ora, dopo 36.2.
