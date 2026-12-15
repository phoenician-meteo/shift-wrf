# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 7594 | 7.594 | 7.623 | 5.00 |
| d02 | 3000 | 6338 | 2.113 | 2.115 | 5.00 |
| d03 | 4800 | 3516 | 0.733 | 0.731 | 2.00 |

- Scrittura dei file: 36 s in tutto.
- Tempo di WRF misurato dal flusso: 7726 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.4 minuti di runner.**
- **Costante: 0.85 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-15_12:00:18 → 2026-12-15_17:00:00.
- d03 parte alle 2026-12-15_15:00:01: prima 11.8 minuti di runner per ora, dopo 45.5.
