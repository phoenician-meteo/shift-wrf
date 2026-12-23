# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11464 | 8.189 | 8.223 | 7.00 |
| d02 | 4200 | 9947 | 2.368 | 2.372 | 7.00 |
| d03 | 9600 | 6203 | 0.646 | 0.646 | 4.00 |

- Scrittura dei file: 47 s in tutto.
- Tempo di WRF misurato dal flusso: 11617 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 27.4 minuti di runner.**
- **Costante: 0.92 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_06:00:18 → 2026-12-24_13:00:00.
- d03 parte alle 2026-12-24_09:00:01: prima 10.4 minuti di runner per ora, dopo 40.0.
