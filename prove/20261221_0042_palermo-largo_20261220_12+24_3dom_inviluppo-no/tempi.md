# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 6171 | 6.171 | 6.196 | 5.00 |
| d02 | 3000 | 5161 | 1.720 | 1.722 | 5.00 |
| d03 | 4800 | 2864 | 0.597 | 0.595 | 2.00 |

- Scrittura dei file: 29 s in tutto.
- Tempo di WRF misurato dal flusso: 6272 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 20.7 minuti di runner.**
- **Costante: 0.69 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_12:00:18 → 2026-12-21_17:00:00.
- d03 parte alle 2026-12-21_15:00:01: prima 9.7 minuti di runner per ora, dopo 36.8.
