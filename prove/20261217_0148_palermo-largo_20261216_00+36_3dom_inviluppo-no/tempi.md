# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 7773 | 7.773 | 7.803 | 5.00 |
| d02 | 3000 | 6449 | 2.150 | 2.152 | 5.00 |
| d03 | 4800 | 3515 | 0.732 | 0.731 | 2.00 |

- Scrittura dei file: 39 s in tutto.
- Tempo di WRF misurato dal flusso: 7908 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.0 minuti di runner.**
- **Costante: 0.87 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-17_12:00:18 → 2026-12-17_17:00:00.
- d03 parte alle 2026-12-17_15:00:01: prima 12.4 minuti di runner per ora, dopo 46.1.
