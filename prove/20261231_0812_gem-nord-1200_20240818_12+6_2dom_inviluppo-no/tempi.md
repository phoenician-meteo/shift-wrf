# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1442 | 6322 | 4.384 | 4.411 | 8.41 |
| d02 | 3243 | 4997 | 1.541 | 1.539 | 6.31 |

- Scrittura dei file: 83 s in tutto.
- Tempo di WRF misurato dal flusso: 6416 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 12.6 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_18:00:21 → 2024-08-19_06:00:00.
- d02 parte alle 2024-08-18_21:00:06: prima 1.3 minuti di runner per ora, dopo 16.3.
