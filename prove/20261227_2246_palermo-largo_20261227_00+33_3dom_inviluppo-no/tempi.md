# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 7387 | 5.276 | 5.296 | 7.00 |
| d02 | 4200 | 6388 | 1.521 | 1.523 | 7.00 |
| d03 | 9600 | 3920 | 0.408 | 0.408 | 4.00 |

- Scrittura dei file: 33 s in tutto.
- Tempo di WRF misurato dal flusso: 7472 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 17.7 minuti di runner.**
- **Costante: 0.59 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-28_09:00:18 → 2026-12-28_16:00:00.
- d03 parte alle 2026-12-28_12:00:01: prima 6.8 minuti di runner per ora, dopo 25.6.
