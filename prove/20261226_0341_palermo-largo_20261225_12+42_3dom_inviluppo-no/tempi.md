# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14315 | 10.225 | 10.269 | 7.00 |
| d02 | 4200 | 12404 | 2.953 | 2.958 | 7.00 |
| d03 | 9600 | 7833 | 0.816 | 0.815 | 4.00 |

- Scrittura dei file: 58 s in tutto.
- Tempo di WRF misurato dal flusso: 14490 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 34.2 minuti di runner.**
- **Costante: 1.14 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-27_06:00:18 → 2026-12-27_13:00:00.
- d03 parte alle 2026-12-27_09:00:01: prima 12.1 minuti di runner per ora, dopo 50.5.
