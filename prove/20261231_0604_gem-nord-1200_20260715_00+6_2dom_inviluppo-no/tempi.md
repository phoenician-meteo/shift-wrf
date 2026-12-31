# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1442 | 5913 | 4.100 | 4.125 | 8.41 |
| d02 | 3243 | 4582 | 1.413 | 1.410 | 6.31 |

- Scrittura dei file: 79 s in tutto.
- Tempo di WRF misurato dal flusso: 6007 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 11.8 minuti di runner.**
- **Costante: 0.75 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-07-15_06:00:21 → 2026-07-15_18:00:00.
- d02 parte alle 2026-07-15_09:00:06: prima 1.3 minuti di runner per ora, dopo 15.2.
