# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 14306 | 5.961 | 5.959 | 12.00 |
| d02 | 7200 | 10978 | 1.525 | 1.524 | 12.00 |

- Scrittura dei file: 102 s in tutto.
- Tempo di WRF misurato dal flusso: 14406 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.9 minuti di runner.**
- **Costante: 1.30 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-22_00:00:18 → 2026-12-22_12:00:00.
