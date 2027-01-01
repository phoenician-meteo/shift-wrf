# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1417 | 19041 | 13.438 | 13.522 | 7.08 |
| d02 | 3025 | 15442 | 5.105 | 5.102 | 5.04 |

- Scrittura dei file: 206 s in tutto.
- Tempo di WRF misurato dal flusso: 19137 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 45.1 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_18:00:18 → 2027-01-04_04:00:00.
- d02 parte alle 2027-01-03_21:00:06: prima 4.3 minuti di runner per ora, dopo 60.9.
