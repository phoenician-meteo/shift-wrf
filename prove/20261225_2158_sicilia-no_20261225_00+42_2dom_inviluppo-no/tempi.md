# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 14711 | 6.130 | 6.125 | 12.00 |
| d02 | 7200 | 11190 | 1.554 | 1.553 | 12.00 |

- Scrittura dei file: 109 s in tutto.
- Tempo di WRF misurato dal flusso: 14864 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 20.4 minuti di runner.**
- **Costante: 1.33 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_18:00:18 → 2026-12-27_06:00:00.
