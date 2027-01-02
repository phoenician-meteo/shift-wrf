# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10199 | 7.285 | 7.312 | 7.00 |
| d02 | 4200 | 8789 | 2.093 | 2.095 | 7.00 |
| d03 | 9600 | 5439 | 0.567 | 0.566 | 4.00 |

- Scrittura dei file: 43 s in tutto.
- Tempo di WRF misurato dal flusso: 10299 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 24.4 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_09:00:18 → 2027-01-02_16:00:00.
- d03 parte alle 2027-01-02_12:00:01: prima 9.3 minuti di runner per ora, dopo 35.5.
