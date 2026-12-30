# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 16509 | 12.311 | 12.392 | 6.71 |
| d02 | 2802 | 13234 | 4.723 | 4.719 | 4.67 |

- Scrittura dei file: 202 s in tutto.
- Tempo di WRF misurato dal flusso: 16604 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 41.3 minuti di runner.**
- **Costante: 0.73 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-30_18:00:18 → 2026-12-31_04:00:00.
- d02 parte alle 2026-12-30_21:00:06: prima 4.1 minuti di runner per ora, dopo 56.9.
