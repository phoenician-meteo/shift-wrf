# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 9215 | 3.072 | 3.070 | 15.00 |
| d02 | 9000 | 1792 | 0.199 | 0.199 | 15.00 |

- Scrittura dei file: 50 s in tutto.
- Tempo di WRF misurato dal flusso: 9311 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 10.2 minuti di runner.**
- **Costante: 1.05 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_21:00:18 → 2026-12-22_12:00:00.
