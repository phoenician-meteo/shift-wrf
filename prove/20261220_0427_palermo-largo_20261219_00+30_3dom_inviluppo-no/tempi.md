# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 8255 | 5.896 | 5.921 | 7.00 |
| d02 | 4200 | 7140 | 1.700 | 1.703 | 7.00 |
| d03 | 9600 | 4422 | 0.461 | 0.460 | 4.00 |

- Scrittura dei file: 38 s in tutto.
- Tempo di WRF misurato dal flusso: 8345 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.7 minuti di runner.**
- **Costante: 0.66 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_06:00:18 → 2026-12-20_13:00:00.
- d03 parte alle 2026-12-20_09:00:01: prima 7.3 minuti di runner per ora, dopo 28.9.
