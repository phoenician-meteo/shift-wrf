# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1398 | 15724 | 11.247 | 11.319 | 6.99 |
| d02 | 2966 | 12698 | 4.281 | 4.279 | 4.94 |

- Scrittura dei file: 170 s in tutto.
- Tempo di WRF misurato dal flusso: 15819 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 37.7 minuti di runner.**
- **Costante: 0.86 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_18:00:18 → 2027-01-03_04:00:00.
- d02 parte alle 2027-01-02_21:00:06: prima 3.7 minuti di runner per ora, dopo 51.4.
