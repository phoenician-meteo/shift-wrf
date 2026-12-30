# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1418 | 14930 | 10.529 | 10.595 | 7.09 |
| d02 | 3035 | 11790 | 3.885 | 3.876 | 5.06 |

- Scrittura dei file: 163 s in tutto.
- Tempo di WRF misurato dal flusso: 15026 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.3 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_06:00:18 → 2026-12-31_16:00:00.
- d02 parte alle 2026-12-31_09:00:06: prima 4.2 minuti di runner per ora, dopo 47.5.
