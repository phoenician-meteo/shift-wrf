# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 8297 | 2.766 | 2.764 | 15.00 |
| d02 | 9000 | 1606 | 0.178 | 0.178 | 15.00 |

- Scrittura dei file: 46 s in tutto.
- Tempo di WRF misurato dal flusso: 8388 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 9.2 minuti di runner.**
- **Costante: 0.95 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-15_21:00:18 → 2026-12-16_12:00:00.
