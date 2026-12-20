# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2600 | 15313 | 5.890 | 5.885 | 13.00 |
| d02 | 7800 | 11805 | 1.513 | 1.512 | 13.00 |

- Scrittura dei file: 118 s in tutto.
- Tempo di WRF misurato dal flusso: 15415 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.6 minuti di runner.**
- **Costante: 1.28 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_15:00:18 → 2026-12-21_04:00:00.
