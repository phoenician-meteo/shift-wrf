# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1604 | 14885 | 9.280 | 9.333 | 9.36 |
| d02 | 3723 | 12015 | 3.227 | 3.222 | 7.24 |

- Scrittura dei file: 189 s in tutto.
- Tempo di WRF misurato dal flusso: 14977 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.7 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_06:00:21 → 2027-01-03_19:00:00.
- d02 parte alle 2027-01-03_09:00:06: prima 2.7 minuti di runner per ora, dopo 33.5.
