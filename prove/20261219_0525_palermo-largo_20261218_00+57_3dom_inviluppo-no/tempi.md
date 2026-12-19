# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 9779 | 6.985 | 7.011 | 7.00 |
| d02 | 4200 | 8437 | 2.009 | 2.011 | 7.00 |
| d03 | 9600 | 5240 | 0.546 | 0.545 | 4.00 |

- Scrittura dei file: 43 s in tutto.
- Tempo di WRF misurato dal flusso: 9879 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.4 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_09:00:18 → 2026-12-20_16:00:00.
- d03 parte alle 2026-12-20_12:00:01: prima 8.8 minuti di runner per ora, dopo 34.1.
