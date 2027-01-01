# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 10487 | 7.491 | 7.524 | 7.00 |
| d02 | 4200 | 9033 | 2.151 | 2.154 | 7.00 |
| d03 | 9600 | 5653 | 0.589 | 0.588 | 4.00 |

- Scrittura dei file: 43 s in tutto.
- Tempo di WRF misurato dal flusso: 10587 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 25.1 minuti di runner.**
- **Costante: 0.84 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_06:00:18 → 2027-01-01_13:00:00.
- d03 parte alle 2027-01-01_09:00:01: prima 9.4 minuti di runner per ora, dopo 36.6.
