# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1562 | 13060 | 8.361 | 8.408 | 9.11 |
| d02 | 3603 | 10457 | 2.902 | 2.897 | 7.01 |

- Scrittura dei file: 178 s in tutto.
- Tempo di WRF misurato dal flusso: 13150 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.0 minuti di runner.**
- **Costante: 0.71 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:21 → 2027-01-02_01:00:00.
- d02 parte alle 2027-01-01_15:00:06: prima 2.7 minuti di runner per ora, dopo 30.3.
