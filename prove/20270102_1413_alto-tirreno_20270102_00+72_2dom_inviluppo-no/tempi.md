# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 414 | 473 | 1.143 | 1.145 | 2.07 |
| d02 | 36 | 105 | 2.922 | 2.672 | 0.06 |

- Scrittura dei file: 8 s in tutto.
- Tempo di WRF misurato dal flusso: 567 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 3.8 minuti di runner.**
- **Costante: 0.09 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-05_00:00:18 → 2027-01-05_03:04:57.
- d02 parte alle 2027-01-05_03:00:06: prima 2.8 minuti di runner per ora, dopo 39.6.
