# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 15180 | 10.843 | 10.884 | 7.00 |
| d02 | 4200 | 13057 | 3.109 | 3.113 | 7.00 |
| d03 | 9600 | 8033 | 0.837 | 0.836 | 4.00 |

- Scrittura dei file: 63 s in tutto.
- Tempo di WRF misurato dal flusso: 15334 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 36.3 minuti di runner.**
- **Costante: 1.21 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_09:00:18 → 2026-12-20_16:00:00.
- d03 parte alle 2026-12-20_12:00:01: prima 13.6 minuti di runner per ora, dopo 53.0.
