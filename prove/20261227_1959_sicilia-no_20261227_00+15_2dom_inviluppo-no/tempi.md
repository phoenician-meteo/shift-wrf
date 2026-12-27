# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 9113 | 3.797 | 3.793 | 12.00 |
| d02 | 7200 | 7004 | 0.973 | 0.972 | 12.00 |

- Scrittura dei file: 81 s in tutto.
- Tempo di WRF misurato dal flusso: 9203 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 12.6 minuti di runner.**
- **Costante: 0.82 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-27_15:00:18 → 2026-12-28_03:00:00.
