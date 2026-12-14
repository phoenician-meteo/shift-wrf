# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 8886 | 8.886 | 8.920 | 5.00 |
| d02 | 3000 | 7399 | 2.466 | 2.470 | 5.00 |
| d03 | 4800 | 4088 | 0.852 | 0.850 | 2.00 |

- Scrittura dei file: 40 s in tutto.
- Tempo di WRF misurato dal flusso: 9040 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.7 minuti di runner.**
- **Costante: 0.99 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-15_12:00:18 → 2026-12-15_17:00:00.
- d03 parte alle 2026-12-15_15:00:01: prima 13.9 minuti di runner per ora, dopo 53.2.
