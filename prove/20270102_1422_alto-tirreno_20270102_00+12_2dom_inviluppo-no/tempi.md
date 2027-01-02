# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1542 | 16149 | 10.473 | 10.531 | 7.71 |
| d02 | 3349 | 12761 | 3.810 | 3.802 | 5.58 |

- Scrittura dei file: 165 s in tutto.
- Tempo di WRF misurato dal flusso: 16244 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.1 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_12:00:18 → 2027-01-02_22:00:00.
- d02 parte alle 2027-01-02_15:00:05: prima 4.5 minuti di runner per ora, dopo 46.4.
