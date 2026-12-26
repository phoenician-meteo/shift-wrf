# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2400 | 9173 | 3.822 | 3.820 | 12.00 |
| d02 | 7200 | 7045 | 0.978 | 0.978 | 12.00 |

- Scrittura dei file: 82 s in tutto.
- Tempo di WRF misurato dal flusso: 9265 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 12.7 minuti di runner.**
- **Costante: 0.83 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-27_18:00:18 → 2026-12-28_06:00:00.
