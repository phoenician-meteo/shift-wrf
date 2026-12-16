# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 13318 | 4.439 | 4.436 | 15.00 |
| d02 | 9000 | 2600 | 0.289 | 0.289 | 15.00 |

- Scrittura dei file: 74 s in tutto.
- Tempo di WRF misurato dal flusso: 13456 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 14.8 minuti di runner.**
- **Costante: 1.52 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-16_21:00:18 → 2026-12-17_12:00:00.
