# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1541 | 17080 | 11.084 | 11.148 | 7.71 |
| d02 | 3400 | 13714 | 4.034 | 4.030 | 5.67 |

- Scrittura dei file: 171 s in tutto.
- Tempo di WRF misurato dal flusso: 17176 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 37.2 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_00:00:18 → 2026-12-31_10:00:00.
- d02 parte alle 2026-12-31_03:00:06: prima 3.7 minuti di runner per ora, dopo 48.7.
