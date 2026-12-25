# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 13377 | 5.574 | 5.571 | 12.00 |
| d02 | 7200 | 10188 | 1.415 | 1.414 | 12.00 |

- Scrittura dei file: 100 s in tutto.
- Tempo di WRF misurato dal flusso: 13478 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 18.6 minuti di runner.**
- **Costante: 1.21 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_00:00:18 → 2026-12-26_12:00:00.
