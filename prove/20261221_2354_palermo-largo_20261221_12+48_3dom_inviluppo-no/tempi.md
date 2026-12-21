# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 7499 | 7.499 | 7.529 | 5.00 |
| d02 | 3000 | 6241 | 2.080 | 2.083 | 5.00 |
| d03 | 4800 | 3435 | 0.716 | 0.714 | 2.00 |

- Scrittura dei file: 35 s in tutto.
- Tempo di WRF misurato dal flusso: 7625 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.1 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-23_12:00:18 → 2026-12-23_17:00:00.
- d03 parte alle 2026-12-23_15:00:01: prima 11.9 minuti di runner per ora, dopo 44.5.
