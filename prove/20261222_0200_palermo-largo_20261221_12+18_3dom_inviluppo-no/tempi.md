# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14918 | 10.656 | 10.701 | 7.00 |
| d02 | 4200 | 12933 | 3.079 | 3.084 | 7.00 |
| d03 | 9600 | 8084 | 0.842 | 0.842 | 4.00 |

- Scrittura dei file: 61 s in tutto.
- Tempo di WRF misurato dal flusso: 15092 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.7 minuti di runner.**
- **Costante: 1.19 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-22_06:00:18 → 2026-12-22_13:00:00.
- d03 parte alle 2026-12-22_09:00:01: prima 12.9 minuti di runner per ora, dopo 52.5.
