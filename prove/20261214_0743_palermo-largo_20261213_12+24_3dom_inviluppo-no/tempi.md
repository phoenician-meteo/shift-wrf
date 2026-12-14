# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 6919 | 6.919 | 6.948 | 5.00 |
| d02 | 3000 | 5810 | 1.937 | 1.940 | 5.00 |
| d03 | 4800 | 3251 | 0.677 | 0.676 | 2.00 |

- Scrittura dei file: 31 s in tutto.
- Tempo di WRF misurato dal flusso: 7071 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.2 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-14_12:00:18 → 2026-12-14_17:00:00.
- d03 parte alle 2026-12-14_15:00:01: prima 10.7 minuti di runner per ora, dopo 41.5.
