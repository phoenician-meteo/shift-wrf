# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14140 | 10.100 | 10.143 | 7.00 |
| d02 | 4200 | 12245 | 2.916 | 2.920 | 7.00 |
| d03 | 9600 | 7620 | 0.794 | 0.793 | 4.00 |

- Scrittura dei file: 58 s in tutto.
- Tempo di WRF misurato dal flusso: 14316 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.8 minuti di runner.**
- **Costante: 1.13 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_06:00:18 → 2026-12-24_13:00:00.
- d03 parte alle 2026-12-24_09:00:01: prima 12.6 minuti di runner per ora, dopo 49.4.
