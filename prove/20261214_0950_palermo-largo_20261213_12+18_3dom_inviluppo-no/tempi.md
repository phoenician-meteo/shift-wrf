# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14470 | 10.336 | 10.381 | 7.00 |
| d02 | 4200 | 12531 | 2.983 | 2.988 | 7.00 |
| d03 | 9600 | 7838 | 0.816 | 0.816 | 4.00 |

- Scrittura dei file: 59 s in tutto.
- Tempo di WRF misurato dal flusso: 14645 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 34.6 minuti di runner.**
- **Costante: 1.16 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-14_06:00:18 → 2026-12-14_13:00:00.
- d03 parte alle 2026-12-14_09:00:01: prima 12.4 minuti di runner per ora, dopo 51.0.
