# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2600 | 20127 | 7.741 | 7.737 | 13.00 |
| d02 | 7800 | 15316 | 1.964 | 1.963 | 13.00 |

- Scrittura dei file: 150 s in tutto.
- Tempo di WRF misurato dal flusso: 20304 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.8 minuti di runner.**
- **Costante: 1.68 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_18:00:18 → 2026-12-22_07:00:00.
