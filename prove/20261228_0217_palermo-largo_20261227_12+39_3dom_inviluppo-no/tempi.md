# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10485 | 7.489 | 7.520 | 7.00 |
| d02 | 4200 | 9102 | 2.167 | 2.171 | 7.00 |
| d03 | 9600 | 5727 | 0.597 | 0.596 | 4.00 |

- Scrittura dei file: 45 s in tutto.
- Tempo di WRF misurato dal flusso: 10636 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.1 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-29_03:00:18 → 2026-12-29_10:00:00.
- d03 parte alle 2026-12-29_06:00:01: prima 9.0 minuti di runner per ora, dopo 36.9.
