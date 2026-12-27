# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 9447 | 6.748 | 6.776 | 7.00 |
| d02 | 4200 | 8159 | 1.943 | 1.946 | 7.00 |
| d03 | 9600 | 5081 | 0.529 | 0.529 | 4.00 |

- Scrittura dei file: 41 s in tutto.
- Tempo di WRF misurato dal flusso: 9548 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 22.6 minuti di runner.**
- **Costante: 0.75 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-29_06:00:18 → 2026-12-29_13:00:00.
- d03 parte alle 2026-12-29_09:00:01: prima 8.2 minuti di runner per ora, dopo 33.2.
