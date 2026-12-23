# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11472 | 8.194 | 8.229 | 7.00 |
| d02 | 4200 | 9961 | 2.372 | 2.375 | 7.00 |
| d03 | 9600 | 6218 | 0.648 | 0.647 | 4.00 |

- Scrittura dei file: 49 s in tutto.
- Tempo di WRF misurato dal flusso: 11587 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 27.4 minuti di runner.**
- **Costante: 0.92 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_03:00:18 → 2026-12-24_10:00:00.
- d03 parte alle 2026-12-24_06:00:01: prima 9.5 minuti di runner per ora, dopo 40.6.
