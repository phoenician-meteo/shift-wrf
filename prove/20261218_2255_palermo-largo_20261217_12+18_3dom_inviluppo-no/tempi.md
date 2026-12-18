# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10125 | 7.232 | 7.263 | 7.00 |
| d02 | 4200 | 8748 | 2.083 | 2.086 | 7.00 |
| d03 | 9600 | 5432 | 0.566 | 0.565 | 4.00 |

- Scrittura dei file: 43 s in tutto.
- Tempo di WRF misurato dal flusso: 10225 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.2 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-18_06:00:18 → 2026-12-18_13:00:00.
- d03 parte alle 2026-12-18_09:00:01: prima 8.8 minuti di runner per ora, dopo 35.6.
