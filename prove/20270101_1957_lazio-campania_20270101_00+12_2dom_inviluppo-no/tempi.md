# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1114 | 8193 | 7.354 | 7.410 | 6.50 |
| d02 | 2256 | 6426 | 2.849 | 2.842 | 4.39 |

- Scrittura dei file: 96 s in tutto.
- Tempo di WRF misurato dal flusso: 8314 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 21.2 minuti di runner.**
- **Costante: 0.71 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:21 → 2027-01-01_20:44:35.
- d02 parte alle 2027-01-01_15:00:06: prima 2.7 minuti di runner per ora, dopo 29.8.
