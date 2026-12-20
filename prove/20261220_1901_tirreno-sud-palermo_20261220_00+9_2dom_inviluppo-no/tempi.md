# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 11048 | 3.683 | 3.677 | 15.00 |
| d02 | 9000 | 2163 | 0.240 | 0.240 | 15.00 |

- Scrittura dei file: 58 s in tutto.
- Tempo di WRF misurato dal flusso: 11152 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 12.3 minuti di runner.**
- **Costante: 1.26 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_09:00:18 → 2026-12-21_00:00:00.
