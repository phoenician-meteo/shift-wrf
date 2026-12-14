# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 15625 | 11.160 | 11.202 | 7.00 |
| d02 | 4200 | 13504 | 3.215 | 3.219 | 7.00 |
| d03 | 9600 | 8383 | 0.873 | 0.872 | 4.00 |

- Scrittura dei file: 59 s in tutto.
- Tempo di WRF misurato dal flusso: 15779 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 37.3 minuti di runner.**
- **Costante: 1.25 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-15_09:00:18 → 2026-12-15_16:00:00.
- d03 parte alle 2026-12-15_12:00:01: prima 13.9 minuti di runner per ora, dopo 54.6.
