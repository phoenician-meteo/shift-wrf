# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 7218 | 7.218 | 7.243 | 5.00 |
| d02 | 3000 | 5988 | 1.996 | 1.998 | 5.00 |
| d03 | 4800 | 3196 | 0.666 | 0.664 | 2.00 |

- Scrittura dei file: 36 s in tutto.
- Tempo di WRF misurato dal flusso: 7350 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.1 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_12:00:18 → 2026-12-26_17:00:00.
- d03 parte alle 2026-12-26_15:00:01: prima 11.7 minuti di runner per ora, dopo 42.5.
