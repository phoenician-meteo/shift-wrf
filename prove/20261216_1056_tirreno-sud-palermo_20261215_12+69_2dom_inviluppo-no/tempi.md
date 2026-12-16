# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 10918 | 3.639 | 3.633 | 15.00 |
| d02 | 9000 | 2131 | 0.237 | 0.237 | 15.00 |

- Scrittura dei file: 57 s in tutto.
- Tempo di WRF misurato dal flusso: 11023 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 12.1 minuti di runner.**
- **Costante: 1.25 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-18_09:00:18 → 2026-12-19_00:00:00.
