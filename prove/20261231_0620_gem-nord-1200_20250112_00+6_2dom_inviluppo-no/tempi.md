# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1442 | 6866 | 4.761 | 4.791 | 8.41 |
| d02 | 3243 | 5420 | 1.671 | 1.669 | 6.31 |

- Scrittura dei file: 87 s in tutto.
- Tempo di WRF misurato dal flusso: 6960 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 13.7 minuti di runner.**
- **Costante: 0.87 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2025-01-12_06:00:21 → 2025-01-12_18:00:00.
- d02 parte alle 2025-01-12_09:00:06: prima 1.5 minuti di runner per ora, dopo 17.7.
