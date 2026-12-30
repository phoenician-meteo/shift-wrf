# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1743 | 19698 | 11.301 | 11.359 | 8.71 |
| d02 | 4006 | 15755 | 3.933 | 3.927 | 6.68 |

- Scrittura dei file: 231 s in tutto.
- Tempo di WRF misurato dal flusso: 19801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 37.9 minuti di runner.**
- **Costante: 0.86 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-30_06:00:18 → 2026-12-30_18:59:22.
- d02 parte alle 2026-12-30_09:00:06: prima 4.1 minuti di runner per ora, dopo 47.8.
