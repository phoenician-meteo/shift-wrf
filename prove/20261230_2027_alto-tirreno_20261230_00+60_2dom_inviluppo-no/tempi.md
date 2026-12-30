# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1686 | 18381 | 10.902 | 10.957 | 8.43 |
| d02 | 3723 | 14741 | 3.960 | 3.954 | 6.21 |

- Scrittura dei file: 168 s in tutto.
- Tempo di WRF misurato dal flusso: 18477 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 36.5 minuti di runner.**
- **Costante: 0.83 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:18 → 2027-01-01_22:00:00.
- d02 parte alle 2027-01-01_15:00:04: prima 4.1 minuti di runner per ora, dopo 47.8.
