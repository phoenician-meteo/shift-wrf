# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14092 | 10.066 | 10.108 | 7.00 |
| d02 | 4200 | 12191 | 2.903 | 2.907 | 7.00 |
| d03 | 9600 | 7604 | 0.792 | 0.791 | 4.00 |

- Scrittura dei file: 59 s in tutto.
- Tempo di WRF misurato dal flusso: 14266 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.7 minuti di runner.**
- **Costante: 1.13 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-17_06:00:18 → 2026-12-17_13:00:00.
- d03 parte alle 2026-12-17_09:00:01: prima 12.3 minuti di runner per ora, dopo 49.5.
