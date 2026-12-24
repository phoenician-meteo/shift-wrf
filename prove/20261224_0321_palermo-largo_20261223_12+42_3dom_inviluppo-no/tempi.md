# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12296 | 8.783 | 8.820 | 7.00 |
| d02 | 4200 | 10626 | 2.530 | 2.534 | 7.00 |
| d03 | 9600 | 6636 | 0.691 | 0.691 | 4.00 |

- Scrittura dei file: 50 s in tutto.
- Tempo di WRF misurato dal flusso: 12413 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.4 minuti di runner.**
- **Costante: 0.98 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_06:00:18 → 2026-12-25_13:00:00.
- d03 parte alle 2026-12-25_09:00:01: prima 11.2 minuti di runner per ora, dopo 42.8.
