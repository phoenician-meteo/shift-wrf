# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 15861 | 5.287 | 5.286 | 15.00 |
| d02 | 9000 | 3223 | 0.358 | 0.358 | 15.00 |

- Scrittura dei file: 82 s in tutto.
- Tempo di WRF misurato dal flusso: 16041 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 17.6 minuti di runner.**
- **Costante: 1.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_21:00:18 → 2027-01-03_12:00:00.
