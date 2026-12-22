# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 16172 | 6.738 | 6.732 | 12.00 |
| d02 | 7200 | 12449 | 1.729 | 1.728 | 12.00 |

- Scrittura dei file: 115 s in tutto.
- Tempo di WRF misurato dal flusso: 16324 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 22.4 minuti di runner.**
- **Costante: 1.46 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_15:00:18 → 2026-12-22_03:00:00.
