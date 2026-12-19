# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10602 | 7.573 | 7.603 | 7.00 |
| d02 | 4200 | 9143 | 2.177 | 2.180 | 7.00 |
| d03 | 9600 | 5553 | 0.578 | 0.578 | 4.00 |

- Scrittura dei file: 48 s in tutto.
- Tempo di WRF misurato dal flusso: 10715 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.3 minuti di runner.**
- **Costante: 0.85 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-19_03:00:18 → 2026-12-19_10:00:00.
- d03 parte alle 2026-12-19_06:00:01: prima 9.3 minuti di runner per ora, dopo 37.2.
