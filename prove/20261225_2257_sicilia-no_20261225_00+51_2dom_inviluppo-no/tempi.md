# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 18131 | 7.554 | 7.551 | 12.00 |
| d02 | 7200 | 13601 | 1.889 | 1.888 | 12.00 |

- Scrittura dei file: 136 s in tutto.
- Tempo di WRF misurato dal flusso: 18306 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.2 minuti di runner.**
- **Costante: 1.64 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-27_03:00:18 → 2026-12-27_15:00:00.
