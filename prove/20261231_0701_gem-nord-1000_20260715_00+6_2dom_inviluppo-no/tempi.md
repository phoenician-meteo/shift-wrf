# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1609 | 9316 | 5.790 | 5.821 | 8.04 |
| d02 | 3602 | 7241 | 2.010 | 2.007 | 6.00 |

- Scrittura dei file: 110 s in tutto.
- Tempo di WRF misurato dal flusso: 9410 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.4 minuti di runner.**
- **Costante: 0.74 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-07-15_06:00:18 → 2026-07-15_18:00:00.
- d02 parte alle 2026-07-15_09:00:06: prima 2.1 minuti di runner per ora, dopo 25.0.
