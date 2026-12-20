# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1800 | 5986 | 3.325 | 3.322 | 9.00 |
| d02 | 5400 | 1134 | 0.210 | 0.210 | 9.00 |

- Scrittura dei file: 32 s in tutto.
- Tempo di WRF misurato dal flusso: 6083 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 11.1 minuti di runner.**
- **Costante: 1.14 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_21:00:18 → 2024-08-19_06:00:00.
