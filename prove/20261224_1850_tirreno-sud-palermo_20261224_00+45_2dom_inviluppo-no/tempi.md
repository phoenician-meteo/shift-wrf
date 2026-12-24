# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 14306 | 4.769 | 4.766 | 15.00 |
| d02 | 9000 | 2950 | 0.328 | 0.328 | 15.00 |

- Scrittura dei file: 78 s in tutto.
- Tempo di WRF misurato dal flusso: 14487 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 15.9 minuti di runner.**
- **Costante: 1.64 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_21:00:18 → 2026-12-26_12:00:00.
