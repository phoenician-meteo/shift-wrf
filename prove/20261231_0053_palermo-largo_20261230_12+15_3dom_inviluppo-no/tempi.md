# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11333 | 8.095 | 8.129 | 7.00 |
| d02 | 4200 | 9845 | 2.344 | 2.348 | 7.00 |
| d03 | 9600 | 6173 | 0.643 | 0.643 | 4.00 |

- Scrittura dei file: 48 s in tutto.
- Tempo di WRF misurato dal flusso: 11485 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 27.1 minuti di runner.**
- **Costante: 0.91 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_03:00:18 → 2026-12-31_10:00:00.
- d03 parte alle 2026-12-31_06:00:01: prima 9.7 minuti di runner per ora, dopo 39.9.
