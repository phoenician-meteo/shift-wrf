# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11974 | 8.553 | 8.589 | 7.00 |
| d02 | 4200 | 10419 | 2.481 | 2.485 | 7.00 |
| d03 | 9600 | 6586 | 0.686 | 0.686 | 4.00 |

- Scrittura dei file: 46 s in tutto.
- Tempo di WRF misurato dal flusso: 12125 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.6 minuti di runner.**
- **Costante: 0.96 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-15_06:00:18 → 2026-12-15_13:00:00.
- d03 parte alle 2026-12-15_09:00:01: prima 10.4 minuti di runner per ora, dopo 42.1.
