# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2276 | 18741 | 8.234 | 8.229 | 11.38 |
| d02 | 6830 | 14043 | 2.056 | 2.055 | 11.38 |

- Scrittura dei file: 135 s in tutto.
- Tempo di WRF misurato dal flusso: 18901 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 27.4 minuti di runner.**
- **Costante: 1.79 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_18:00:18 → 2026-12-25_05:22:48.
