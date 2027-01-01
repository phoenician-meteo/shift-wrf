# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1438 | 15376 | 10.692 | 10.756 | 7.19 |
| d02 | 3101 | 12155 | 3.920 | 3.911 | 5.17 |

- Scrittura dei file: 168 s in tutto.
- Tempo di WRF misurato dal flusso: 15471 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.9 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_12:00:18 → 2027-01-02_22:00:00.
- d02 parte alle 2027-01-02_15:00:05: prima 4.6 minuti di runner per ora, dopo 47.7.
