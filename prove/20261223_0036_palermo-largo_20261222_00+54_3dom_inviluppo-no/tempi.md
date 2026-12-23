# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11748 | 8.392 | 8.427 | 7.00 |
| d02 | 4200 | 10189 | 2.426 | 2.430 | 7.00 |
| d03 | 9600 | 6331 | 0.660 | 0.659 | 4.00 |

- Scrittura dei file: 47 s in tutto.
- Tempo di WRF misurato dal flusso: 11900 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.1 minuti di runner.**
- **Costante: 0.94 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_06:00:18 → 2026-12-24_13:00:00.
- d03 parte alle 2026-12-24_09:00:01: prima 10.6 minuti di runner per ora, dopo 41.0.
