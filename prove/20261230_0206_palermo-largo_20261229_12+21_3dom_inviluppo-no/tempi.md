# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 15456 | 11.040 | 11.081 | 7.00 |
| d02 | 4200 | 13302 | 3.167 | 3.171 | 7.00 |
| d03 | 9600 | 8120 | 0.846 | 0.845 | 4.00 |

- Scrittura dei file: 62 s in tutto.
- Tempo di WRF misurato dal flusso: 15613 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 36.9 minuti di runner.**
- **Costante: 1.23 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-30_09:00:18 → 2026-12-30_16:00:00.
- d03 parte alle 2026-12-30_12:00:01: prima 14.1 minuti di runner per ora, dopo 53.8.
