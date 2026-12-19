# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 13000 | 4.333 | 4.332 | 15.00 |
| d02 | 9000 | 2543 | 0.283 | 0.283 | 15.00 |

- Scrittura dei file: 65 s in tutto.
- Tempo di WRF misurato dal flusso: 13156 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 14.4 minuti di runner.**
- **Costante: 1.49 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_21:00:18 → 2026-12-22_12:00:00.
