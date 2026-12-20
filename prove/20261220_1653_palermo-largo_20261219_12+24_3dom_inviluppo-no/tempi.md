# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 6734 | 6.734 | 6.761 | 5.00 |
| d02 | 3000 | 5620 | 1.873 | 1.876 | 5.00 |
| d03 | 4800 | 3093 | 0.644 | 0.643 | 2.00 |

- Scrittura dei file: 32 s in tutto.
- Tempo di WRF misurato dal flusso: 6885 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 22.5 minuti di runner.**
- **Costante: 0.75 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_12:00:18 → 2026-12-20_17:00:00.
- d03 parte alle 2026-12-20_15:00:01: prima 10.8 minuti di runner per ora, dopo 39.9.
