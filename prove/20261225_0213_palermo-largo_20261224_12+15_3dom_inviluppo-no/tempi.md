# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 8505 | 6.075 | 6.101 | 7.00 |
| d02 | 4200 | 7441 | 1.772 | 1.774 | 7.00 |
| d03 | 9600 | 4745 | 0.494 | 0.494 | 4.00 |

- Scrittura dei file: 36 s in tutto.
- Tempo di WRF misurato dal flusso: 8590 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 20.3 minuti di runner.**
- **Costante: 0.68 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_03:00:18 → 2026-12-25_10:00:00.
- d03 parte alle 2026-12-25_06:00:01: prima 7.0 minuti di runner per ora, dopo 30.2.
