# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 14990 | 11.178 | 11.252 | 6.71 |
| d02 | 2802 | 11872 | 4.237 | 4.233 | 4.67 |

- Scrittura dei file: 196 s in tutto.
- Tempo di WRF misurato dal flusso: 15086 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 37.5 minuti di runner.**
- **Costante: 0.66 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-29_18:00:18 → 2026-12-30_04:00:00.
- d02 parte alle 2026-12-29_21:00:06: prima 3.8 minuti di runner per ora, dopo 51.6.
