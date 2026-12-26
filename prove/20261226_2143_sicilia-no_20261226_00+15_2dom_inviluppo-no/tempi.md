# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 10023 | 4.176 | 4.171 | 12.00 |
| d02 | 7200 | 7643 | 1.062 | 1.061 | 12.00 |

- Scrittura dei file: 84 s in tutto.
- Tempo di WRF misurato dal flusso: 10117 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 13.9 minuti di runner.**
- **Costante: 0.91 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_15:00:18 → 2026-12-27_03:00:00.
