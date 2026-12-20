# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 7830 | 7.830 | 7.861 | 5.00 |
| d02 | 3000 | 6506 | 2.169 | 2.172 | 5.00 |
| d03 | 4800 | 3547 | 0.739 | 0.737 | 2.00 |

- Scrittura dei file: 39 s in tutto.
- Tempo di WRF misurato dal flusso: 8006 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.2 minuti di runner.**
- **Costante: 0.88 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_12:00:18 → 2026-12-20_17:00:00.
- d03 parte alle 2026-12-20_15:00:01: prima 12.5 minuti di runner per ora, dopo 46.5.
