# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 8952 | 8.952 | 8.993 | 5.00 |
| d02 | 3000 | 7509 | 2.503 | 2.507 | 5.00 |
| d03 | 4800 | 4210 | 0.877 | 0.876 | 2.00 |

- Scrittura dei file: 41 s in tutto.
- Tempo di WRF misurato dal flusso: 9127 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 30.0 minuti di runner.**
- **Costante: 1.00 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-22_12:00:18 → 2026-12-22_17:00:00.
- d03 parte alle 2026-12-22_15:00:01: prima 13.8 minuti di runner per ora, dopo 53.9.
