# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1057 | 19613 | 18.555 | 18.700 | 5.29 |
| d02 | 3173 | 18532 | 5.841 | 5.857 | 5.29 |
| d03 | 5495 | 16059 | 2.922 | 2.922 | 2.29 |
| d04 | 21981 | 11051 | 0.503 | 0.503 | 2.29 |

- Scrittura dei file: 82 s in tutto.
- Tempo di WRF misurato dal flusso: 19801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 62.3 minuti di runner.**
- **Costante: 0.59 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_21:00:18 → 2024-08-19_02:17:06.
- d03 parte alle 2024-08-19_00:00:01: prima 9.7 minuti di runner per ora, dopo 130.3.
- d04 parte alle 2024-08-19_00:00:00: prima 9.7 minuti di runner per ora, dopo 130.0.
