# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1000 | 8679 | 8.679 | 8.716 | 5.00 |
| d02 | 3000 | 7216 | 2.405 | 2.409 | 5.00 |
| d03 | 4800 | 3930 | 0.819 | 0.818 | 2.00 |

- Scrittura dei file: 40 s in tutto.
- Tempo di WRF misurato dal flusso: 8853 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.1 minuti di runner.**
- **Costante: 0.97 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_12:00:18 → 2027-01-03_17:00:00.
- d03 parte alle 2027-01-03_15:00:01: prima 13.8 minuti di runner per ora, dopo 51.6.
