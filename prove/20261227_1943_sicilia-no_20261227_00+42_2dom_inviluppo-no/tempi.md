# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 8179 | 3.408 | 3.406 | 12.00 |
| d02 | 7200 | 6186 | 0.859 | 0.859 | 12.00 |

- Scrittura dei file: 76 s in tutto.
- Tempo di WRF misurato dal flusso: 8269 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 11.4 minuti di runner.**
- **Costante: 0.74 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-28_18:00:18 → 2026-12-29_06:00:00.
