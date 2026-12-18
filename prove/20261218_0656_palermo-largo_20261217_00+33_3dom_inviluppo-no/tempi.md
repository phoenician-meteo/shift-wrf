# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 15263 | 10.902 | 10.942 | 7.00 |
| d02 | 4200 | 13133 | 3.127 | 3.131 | 7.00 |
| d03 | 9600 | 7984 | 0.832 | 0.831 | 4.00 |

- Scrittura dei file: 62 s in tutto.
- Tempo di WRF misurato dal flusso: 15416 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 36.5 minuti di runner.**
- **Costante: 1.22 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-18_09:00:18 → 2026-12-18_16:00:00.
- d03 parte alle 2026-12-18_12:00:01: prima 14.1 minuti di runner per ora, dopo 53.0.
