# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 8078 | 5.770 | 5.794 | 7.00 |
| d02 | 4200 | 6985 | 1.663 | 1.666 | 7.00 |
| d03 | 9600 | 4355 | 0.454 | 0.453 | 4.00 |

- Scrittura dei file: 35 s in tutto.
- Tempo di WRF misurato dal flusso: 8166 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.3 minuti di runner.**
- **Costante: 0.65 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-23_03:00:18 → 2026-12-23_10:00:00.
- d03 parte alle 2026-12-23_06:00:01: prima 7.2 minuti di runner per ora, dopo 28.2.
