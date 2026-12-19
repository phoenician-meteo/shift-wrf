# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 601 | 1844 | 3.069 | 3.060 | 3.00 |
| d02 | 1803 | 1184 | 0.657 | 0.656 | 3.00 |
| d03 | 13 | 39 | 2.994 | 2.994 | 0.01 |
| d04 | 41 | 23 | 0.570 | 0.517 | 0.01 |

- Scrittura dei file: 16 s in tutto.
- Tempo di WRF misurato dal flusso: 2008 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 10.2 minuti di runner.**
- **Costante: 0.12 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_21:00:18 → 2024-08-19_00:00:18.
- d03 parte alle 2024-08-19_00:00:01: prima 10.0 minuti di runner per ora, dopo 147.0.
- d04 parte alle 2024-08-19_00:00:00: prima 10.0 minuti di runner per ora, dopo 83.5.
