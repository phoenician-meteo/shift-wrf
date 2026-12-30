# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 8558 | 6.113 | 6.140 | 7.00 |
| d02 | 4200 | 7435 | 1.770 | 1.773 | 7.00 |
| d03 | 9600 | 4667 | 0.486 | 0.486 | 4.00 |

- Scrittura dei file: 37 s in tutto.
- Tempo di WRF misurato dal flusso: 8649 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 20.5 minuti di runner.**
- **Costante: 0.68 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-30_06:00:18 → 2026-12-30_13:00:00.
- d03 parte alle 2026-12-30_09:00:01: prima 7.3 minuti di runner per ora, dopo 30.2.
