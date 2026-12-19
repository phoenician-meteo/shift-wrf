# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12908 | 9.220 | 9.258 | 7.00 |
| d02 | 4200 | 11090 | 2.640 | 2.645 | 7.00 |
| d03 | 9600 | 6693 | 0.697 | 0.696 | 4.00 |

- Scrittura dei file: 57 s in tutto.
- Tempo di WRF misurato dal flusso: 13043 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 30.9 minuti di runner.**
- **Costante: 1.03 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-19_06:00:18 → 2026-12-19_13:00:00.
- d03 parte alle 2026-12-19_09:00:01: prima 11.7 minuti di runner per ora, dopo 45.0.
