# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 9970 | 4.154 | 4.152 | 12.00 |
| d02 | 7200 | 7526 | 1.045 | 1.045 | 12.00 |

- Scrittura dei file: 85 s in tutto.
- Tempo di WRF misurato dal flusso: 10065 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 13.8 minuti di runner.**
- **Costante: 0.90 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-28_03:00:18 → 2026-12-28_15:00:00.
