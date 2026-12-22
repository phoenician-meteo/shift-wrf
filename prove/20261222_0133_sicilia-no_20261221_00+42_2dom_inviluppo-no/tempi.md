# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2321 | 18726 | 8.068 | 8.064 | 11.61 |
| d02 | 6963 | 14246 | 2.046 | 2.045 | 11.61 |

- Scrittura dei file: 137 s in tutto.
- Tempo di WRF misurato dal flusso: 18901 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.9 minuti di runner.**
- **Costante: 1.75 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-22_18:00:18 → 2026-12-23_05:36:18.
