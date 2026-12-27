# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 8475 | 2.825 | 2.824 | 15.00 |
| d02 | 9000 | 1647 | 0.183 | 0.183 | 15.00 |

- Scrittura dei file: 46 s in tutto.
- Tempo di WRF misurato dal flusso: 8563 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 9.4 minuti di runner.**
- **Costante: 0.97 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-27_21:00:18 → 2026-12-28_12:00:00.
