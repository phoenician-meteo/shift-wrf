# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 8638 | 2.879 | 2.878 | 15.00 |
| d02 | 9000 | 1699 | 0.189 | 0.189 | 15.00 |

- Scrittura dei file: 47 s in tutto.
- Tempo di WRF misurato dal flusso: 8733 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 9.6 minuti di runner.**
- **Costante: 0.99 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_21:00:18 → 2026-12-27_12:00:00.
