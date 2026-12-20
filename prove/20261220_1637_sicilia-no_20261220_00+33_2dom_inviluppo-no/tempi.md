# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2600 | 17752 | 6.828 | 6.823 | 13.00 |
| d02 | 7800 | 13624 | 1.747 | 1.746 | 13.00 |

- Scrittura dei file: 124 s in tutto.
- Tempo di WRF misurato dal flusso: 17904 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 22.7 minuti di runner.**
- **Costante: 1.48 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_09:00:18 → 2026-12-21_22:00:00.
