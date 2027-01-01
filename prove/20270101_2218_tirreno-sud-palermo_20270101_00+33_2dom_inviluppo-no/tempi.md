# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 13458 | 4.486 | 4.481 | 15.00 |
| d02 | 9000 | 2636 | 0.293 | 0.293 | 15.00 |

- Scrittura dei file: 66 s in tutto.
- Tempo di WRF misurato dal flusso: 13615 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 14.9 minuti di runner.**
- **Costante: 1.54 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_09:00:18 → 2027-01-03_00:00:00.
