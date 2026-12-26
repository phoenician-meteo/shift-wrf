# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 8283 | 8.283 | 8.318 | 5.00 |
| d02 | 3000 | 6936 | 2.312 | 2.315 | 5.00 |
| d03 | 4800 | 3877 | 0.808 | 0.806 | 2.00 |

- Scrittura dei file: 38 s in tutto.
- Tempo di WRF misurato dal flusso: 8460 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 27.7 minuti di runner.**
- **Costante: 0.93 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-27_12:00:18 → 2026-12-27_17:00:00.
- d03 parte alle 2026-12-27_15:00:01: prima 12.8 minuti di runner per ora, dopo 49.8.
