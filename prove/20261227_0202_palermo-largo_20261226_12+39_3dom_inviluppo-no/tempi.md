# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10556 | 7.540 | 7.570 | 7.00 |
| d02 | 4200 | 9071 | 2.160 | 2.163 | 7.00 |
| d03 | 9600 | 5636 | 0.587 | 0.587 | 4.00 |

- Scrittura dei file: 47 s in tutto.
- Tempo di WRF misurato dal flusso: 10707 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.2 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-28_03:00:18 → 2026-12-28_10:00:00.
- d03 parte alle 2026-12-28_06:00:01: prima 9.6 minuti di runner per ora, dopo 36.8.
