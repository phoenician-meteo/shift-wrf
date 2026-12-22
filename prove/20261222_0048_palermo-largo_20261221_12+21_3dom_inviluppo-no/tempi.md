# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10749 | 7.678 | 7.707 | 7.00 |
| d02 | 4200 | 9271 | 2.207 | 2.210 | 7.00 |
| d03 | 9600 | 5783 | 0.602 | 0.602 | 4.00 |

- Scrittura dei file: 44 s in tutto.
- Tempo di WRF misurato dal flusso: 10850 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.7 minuti di runner.**
- **Costante: 0.86 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-22_09:00:18 → 2026-12-22_16:00:00.
- d03 parte alle 2026-12-22_12:00:01: prima 9.5 minuti di runner per ora, dopo 37.6.
