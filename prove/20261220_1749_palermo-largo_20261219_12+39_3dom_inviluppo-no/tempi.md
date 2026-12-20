# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10157 | 7.255 | 7.285 | 7.00 |
| d02 | 4200 | 8791 | 2.093 | 2.096 | 7.00 |
| d03 | 9600 | 5421 | 0.565 | 0.565 | 4.00 |

- Scrittura dei file: 44 s in tutto.
- Tempo di WRF misurato dal flusso: 10257 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.3 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_03:00:18 → 2026-12-21_10:00:00.
- d03 parte alle 2026-12-21_06:00:01: prima 8.7 minuti di runner per ora, dopo 35.8.
