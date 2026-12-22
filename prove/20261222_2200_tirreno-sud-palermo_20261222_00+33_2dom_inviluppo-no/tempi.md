# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 15382 | 5.127 | 5.120 | 15.00 |
| d02 | 9000 | 3128 | 0.348 | 0.347 | 15.00 |

- Scrittura dei file: 79 s in tutto.
- Tempo di WRF misurato dal flusso: 15561 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 17.1 minuti di runner.**
- **Costante: 1.76 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-23_09:00:18 → 2026-12-24_00:00:00.
