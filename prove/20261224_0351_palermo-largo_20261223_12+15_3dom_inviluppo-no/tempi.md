# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14036 | 10.026 | 10.068 | 7.00 |
| d02 | 4200 | 12221 | 2.910 | 2.914 | 7.00 |
| d03 | 9600 | 7716 | 0.804 | 0.803 | 4.00 |

- Scrittura dei file: 58 s in tutto.
- Tempo di WRF misurato dal flusso: 14210 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.6 minuti di runner.**
- **Costante: 1.12 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_03:00:18 → 2026-12-24_10:00:00.
- d03 parte alle 2026-12-24_06:00:01: prima 11.7 minuti di runner per ora, dopo 49.7.
