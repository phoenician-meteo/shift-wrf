# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 13221 | 9.444 | 9.478 | 7.00 |
| d02 | 4200 | 11352 | 2.703 | 2.706 | 7.00 |
| d03 | 9600 | 6982 | 0.727 | 0.727 | 4.00 |

- Scrittura dei file: 55 s in tutto.
- Tempo di WRF misurato dal flusso: 13353 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 31.6 minuti di runner.**
- **Costante: 1.06 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-23_09:00:18 → 2026-12-23_16:00:00.
- d03 parte alle 2026-12-23_12:00:01: prima 12.1 minuti di runner per ora, dopo 46.0.
