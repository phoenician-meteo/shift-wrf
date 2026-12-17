# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10035 | 7.168 | 7.198 | 7.00 |
| d02 | 4200 | 8660 | 2.062 | 2.065 | 7.00 |
| d03 | 9600 | 5365 | 0.559 | 0.558 | 4.00 |

- Scrittura dei file: 43 s in tutto.
- Tempo di WRF misurato dal flusso: 10135 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.0 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-18_06:00:18 → 2026-12-18_13:00:00.
- d03 parte alle 2026-12-18_09:00:01: prima 8.9 minuti di runner per ora, dopo 35.1.
