# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1200 | 4670 | 3.891 | 3.880 | 6.00 |
| d02 | 3600 | 3505 | 0.974 | 0.971 | 6.00 |

- Scrittura dei file: 43 s in tutto.
- Tempo di WRF misurato dal flusso: 4764 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 12.9 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_15:00:18 → 2026-12-25_21:00:00.
