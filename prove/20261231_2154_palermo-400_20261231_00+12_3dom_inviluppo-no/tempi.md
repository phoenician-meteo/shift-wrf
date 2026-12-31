# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1715 | 13509 | 7.877 | 7.911 | 10.00 |
| d02 | 5145 | 12627 | 2.454 | 2.458 | 10.00 |
| d03 | 14409 | 9360 | 0.650 | 0.649 | 7.00 |

- Scrittura dei file: 62 s in tutto.
- Tempo di WRF misurato dal flusso: 13603 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 22.6 minuti di runner.**
- **Costante: 0.69 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_12:00:21 → 2026-12-31_22:00:15.
- d03 parte alle 2026-12-31_15:00:01: prima 5.0 minuti di runner per ora, dopo 30.0.
