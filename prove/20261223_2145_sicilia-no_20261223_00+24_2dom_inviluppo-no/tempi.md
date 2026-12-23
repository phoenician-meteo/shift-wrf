# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 13596 | 5.665 | 5.662 | 12.00 |
| d02 | 7200 | 10359 | 1.439 | 1.438 | 12.00 |

- Scrittura dei file: 100 s in tutto.
- Tempo di WRF misurato dal flusso: 13697 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 18.9 minuti di runner.**
- **Costante: 1.23 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_00:00:18 → 2026-12-24_12:00:00.
