# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 5930 | 5.930 | 5.952 | 5.00 |
| d02 | 3000 | 4923 | 1.641 | 1.643 | 5.00 |
| d03 | 4800 | 2690 | 0.560 | 0.559 | 2.00 |

- Scrittura dei file: 29 s in tutto.
- Tempo di WRF misurato dal flusso: 6031 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 19.8 minuti di runner.**
- **Costante: 0.66 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_12:00:18 → 2027-01-02_17:00:00.
- d03 parte alle 2027-01-02_15:00:01: prima 9.7 minuti di runner per ora, dopo 34.9.
