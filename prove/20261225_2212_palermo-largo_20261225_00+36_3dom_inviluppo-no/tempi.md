# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 4331 | 4.331 | 4.347 | 5.00 |
| d02 | 3000 | 3614 | 1.205 | 1.206 | 5.00 |
| d03 | 4800 | 1963 | 0.409 | 0.408 | 2.00 |

- Scrittura dei file: 22 s in tutto.
- Tempo di WRF misurato dal flusso: 4416 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 14.5 minuti di runner.**
- **Costante: 0.48 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-26_12:00:18 → 2026-12-26_17:00:00.
- d03 parte alle 2026-12-26_15:00:01: prima 7.0 minuti di runner per ora, dopo 25.5.
