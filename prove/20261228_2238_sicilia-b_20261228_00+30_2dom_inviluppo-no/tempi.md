# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 16037 | 11.959 | 12.038 | 6.71 |
| d02 | 2802 | 12673 | 4.523 | 4.514 | 4.67 |

- Scrittura dei file: 197 s in tutto.
- Tempo di WRF misurato dal flusso: 16133 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 40.1 minuti di runner.**
- **Costante: 0.71 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-29_06:00:18 → 2026-12-29_16:00:00.
- d02 parte alle 2026-12-29_09:00:06: prima 4.4 minuti di runner per ora, dopo 55.1.
