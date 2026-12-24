# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 18654 | 7.772 | 7.764 | 12.00 |
| d02 | 7200 | 14176 | 1.969 | 1.967 | 12.00 |

- Scrittura dei file: 138 s in tutto.
- Tempo di WRF misurato dal flusso: 18830 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.9 minuti di runner.**
- **Costante: 1.69 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_15:00:18 → 2026-12-25_03:00:00.
