# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 17429 | 12.997 | 13.083 | 6.71 |
| d02 | 2802 | 13918 | 4.967 | 4.958 | 4.67 |

- Scrittura dei file: 205 s in tutto.
- Tempo di WRF misurato dal flusso: 17524 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 43.6 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_06:00:18 → 2026-12-31_16:00:00.
- d02 parte alle 2026-12-31_09:00:06: prima 4.7 minuti di runner per ora, dopo 59.9.
