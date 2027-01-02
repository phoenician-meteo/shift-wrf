# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 11916 | 8.512 | 8.548 | 7.00 |
| d02 | 4200 | 10326 | 2.459 | 2.462 | 7.00 |
| d03 | 9600 | 6455 | 0.672 | 0.672 | 4.00 |

- Scrittura dei file: 48 s in tutto.
- Tempo di WRF misurato dal flusso: 12068 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.5 minuti di runner.**
- **Costante: 0.95 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_06:00:18 → 2027-01-02_13:00:00.
- d03 parte alle 2027-01-02_09:00:01: prima 10.5 minuti di runner per ora, dopo 41.8.
