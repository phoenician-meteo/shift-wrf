# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1465 | 14422 | 9.844 | 9.901 | 7.33 |
| d02 | 3182 | 11316 | 3.556 | 3.549 | 5.30 |

- Scrittura dei file: 160 s in tutto.
- Tempo di WRF misurato dal flusso: 14517 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.0 minuti di runner.**
- **Costante: 0.75 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_12:00:18 → 2026-12-31_22:00:00.
- d02 parte alle 2026-12-31_15:00:06: prima 4.2 minuti di runner per ora, dopo 43.7.
