# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1800 | 12659 | 7.033 | 7.026 | 9.00 |
| d02 | 5400 | 10075 | 1.866 | 1.864 | 9.00 |

- Scrittura dei file: 107 s in tutto.
- Tempo di WRF misurato dal flusso: 12754 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.4 minuti di runner.**
- **Costante: 0.89 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-28_09:00:18 → 2026-12-28_18:00:00.
