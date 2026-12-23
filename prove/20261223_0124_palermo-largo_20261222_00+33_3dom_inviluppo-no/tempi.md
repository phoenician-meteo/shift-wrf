# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14655 | 10.468 | 10.507 | 7.00 |
| d02 | 4200 | 12670 | 3.017 | 3.021 | 7.00 |
| d03 | 9600 | 7929 | 0.826 | 0.825 | 4.00 |

- Scrittura dei file: 58 s in tutto.
- Tempo di WRF misurato dal flusso: 14831 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.0 minuti di runner.**
- **Costante: 1.17 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-23_09:00:18 → 2026-12-23_16:00:00.
- d03 parte alle 2026-12-23_12:00:01: prima 13.2 minuti di runner per ora, dopo 51.1.
