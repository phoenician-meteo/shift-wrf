# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1536 | 13206 | 8.597 | 8.647 | 7.68 |
| d02 | 3377 | 10420 | 3.086 | 3.084 | 5.63 |

- Scrittura dei file: 147 s in tutto.
- Tempo di WRF misurato dal flusso: 13297 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.8 minuti di runner.**
- **Costante: 0.65 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_00:00:18 → 2027-01-01_10:00:00.
- d02 parte alle 2027-01-01_03:00:04: prima 3.0 minuti di runner per ora, dopo 38.0.
