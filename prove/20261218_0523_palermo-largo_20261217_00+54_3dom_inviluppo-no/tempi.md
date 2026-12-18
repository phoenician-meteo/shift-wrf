# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 9746 | 6.961 | 6.990 | 7.00 |
| d02 | 4200 | 8385 | 1.996 | 2.000 | 7.00 |
| d03 | 9600 | 5151 | 0.537 | 0.536 | 4.00 |

- Scrittura dei file: 42 s in tutto.
- Tempo di WRF misurato dal flusso: 9847 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.3 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-19_06:00:18 → 2026-12-19_13:00:00.
- d03 parte alle 2026-12-19_09:00:01: prima 8.9 minuti di runner per ora, dopo 33.9.
