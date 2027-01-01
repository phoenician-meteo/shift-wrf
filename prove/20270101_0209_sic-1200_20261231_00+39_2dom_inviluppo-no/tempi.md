# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1562 | 12867 | 8.238 | 8.283 | 9.11 |
| d02 | 3603 | 10326 | 2.866 | 2.864 | 7.01 |

- Scrittura dei file: 179 s in tutto.
- Tempo di WRF misurato dal flusso: 12959 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.7 minuti di runner.**
- **Costante: 0.70 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_15:00:21 → 2027-01-02_04:00:00.
- d02 parte alle 2027-01-01_18:00:06: prima 2.4 minuti di runner per ora, dopo 29.9.
