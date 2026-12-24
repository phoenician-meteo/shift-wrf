# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 5805 | 5.805 | 5.826 | 5.00 |
| d02 | 3000 | 4804 | 1.601 | 1.603 | 5.00 |
| d03 | 4800 | 2625 | 0.547 | 0.546 | 2.00 |

- Scrittura dei file: 28 s in tutto.
- Tempo di WRF misurato dal flusso: 5906 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.4 minuti di runner.**
- **Costante: 0.65 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_12:00:18 → 2026-12-25_17:00:00.
- d03 parte alle 2026-12-25_15:00:01: prima 9.4 minuti di runner per ora, dopo 34.1.
