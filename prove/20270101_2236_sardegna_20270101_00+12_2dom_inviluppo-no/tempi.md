# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1581 | 15906 | 10.061 | 10.116 | 9.22 |
| d02 | 3238 | 12590 | 3.888 | 3.882 | 6.30 |

- Scrittura dei file: 160 s in tutto.
- Tempo di WRF misurato dal flusso: 16002 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.9 minuti di runner.**
- **Costante: 0.77 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:21 → 2027-01-01_22:00:00.
- d02 parte alle 2027-01-01_15:00:06: prima 3.3 minuti di runner per ora, dopo 36.3.
