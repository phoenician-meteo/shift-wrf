# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 12078 | 4.026 | 4.024 | 15.00 |
| d02 | 9000 | 2434 | 0.270 | 0.270 | 15.00 |

- Scrittura dei file: 63 s in tutto.
- Tempo di WRF misurato dal flusso: 12236 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 13.4 minuti di runner.**
- **Costante: 1.38 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_21:00:18 → 2026-12-26_12:00:00.
