# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 15044 | 5.015 | 5.013 | 15.00 |
| d02 | 9000 | 3073 | 0.341 | 0.341 | 15.00 |

- Scrittura dei file: 79 s in tutto.
- Tempo di WRF misurato dal flusso: 15227 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 16.7 minuti di runner.**
- **Costante: 1.72 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_21:00:18 → 2027-01-01_12:00:00.
