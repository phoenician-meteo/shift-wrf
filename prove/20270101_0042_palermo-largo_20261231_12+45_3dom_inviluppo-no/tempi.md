# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10675 | 7.625 | 7.652 | 7.00 |
| d02 | 4200 | 9172 | 2.184 | 2.187 | 7.00 |
| d03 | 9600 | 5677 | 0.591 | 0.591 | 4.00 |

- Scrittura dei file: 44 s in tutto.
- Tempo di WRF misurato dal flusso: 10781 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.5 minuti di runner.**
- **Costante: 0.85 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_09:00:18 → 2027-01-02_16:00:00.
- d03 parte alle 2027-01-02_12:00:01: prima 10.1 minuti di runner per ora, dopo 36.8.
