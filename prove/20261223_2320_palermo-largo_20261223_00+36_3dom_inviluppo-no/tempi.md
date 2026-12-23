# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 7603 | 7.603 | 7.632 | 5.00 |
| d02 | 3000 | 6310 | 2.103 | 2.106 | 5.00 |
| d03 | 4800 | 3439 | 0.717 | 0.715 | 2.00 |

- Scrittura dei file: 38 s in tutto.
- Tempo di WRF misurato dal flusso: 7778 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.4 minuti di runner.**
- **Costante: 0.85 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_12:00:18 → 2026-12-24_17:00:00.
- d03 parte alle 2026-12-24_15:00:01: prima 12.0 minuti di runner per ora, dopo 45.3.
