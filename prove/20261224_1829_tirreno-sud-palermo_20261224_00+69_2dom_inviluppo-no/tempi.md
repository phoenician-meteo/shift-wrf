# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 13043 | 4.348 | 4.344 | 15.00 |
| d02 | 9000 | 2601 | 0.289 | 0.289 | 15.00 |

- Scrittura dei file: 69 s in tutto.
- Tempo di WRF misurato dal flusso: 13226 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 14.5 minuti di runner.**
- **Costante: 1.49 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_21:00:18 → 2026-12-27_12:00:00.
