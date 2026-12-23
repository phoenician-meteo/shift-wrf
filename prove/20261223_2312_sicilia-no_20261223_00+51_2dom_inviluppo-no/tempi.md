# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2372 | 18720 | 7.892 | 7.889 | 11.86 |
| d02 | 7118 | 14168 | 1.991 | 1.990 | 11.86 |

- Scrittura dei file: 135 s in tutto.
- Tempo di WRF misurato dal flusso: 18900 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.3 minuti di runner.**
- **Costante: 1.72 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_03:00:18 → 2026-12-25_14:51:36.
