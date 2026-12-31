# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1346 | 17710 | 13.157 | 13.246 | 6.73 |
| d02 | 2821 | 14310 | 5.073 | 5.064 | 4.70 |

- Scrittura dei file: 216 s in tutto.
- Tempo di WRF misurato dal flusso: 17801 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 44.2 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-03_06:00:18 → 2027-01-03_16:00:00.
- d02 parte alle 2027-01-03_09:00:06: prima 4.7 minuti di runner per ora, dopo 60.6.
