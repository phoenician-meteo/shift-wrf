# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 10141 | 3.380 | 3.374 | 15.00 |
| d02 | 9000 | 2010 | 0.223 | 0.223 | 15.00 |

- Scrittura dei file: 54 s in tutto.
- Tempo di WRF misurato dal flusso: 10245 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 11.2 minuti di runner.**
- **Costante: 1.16 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-16_09:00:18 → 2026-12-17_00:00:00.
