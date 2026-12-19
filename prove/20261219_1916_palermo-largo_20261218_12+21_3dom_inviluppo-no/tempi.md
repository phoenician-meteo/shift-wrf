# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10830 | 7.736 | 7.763 | 7.00 |
| d02 | 4200 | 9323 | 2.220 | 2.223 | 7.00 |
| d03 | 9600 | 5623 | 0.586 | 0.585 | 4.00 |

- Scrittura dei file: 47 s in tutto.
- Tempo di WRF misurato dal flusso: 10982 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.9 minuti di runner.**
- **Costante: 0.86 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-19_09:00:18 → 2026-12-19_16:00:00.
- d03 parte alle 2026-12-19_12:00:01: prima 10.6 minuti di runner per ora, dopo 37.2.
