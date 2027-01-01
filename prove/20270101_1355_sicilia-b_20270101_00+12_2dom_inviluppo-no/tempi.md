# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 14453 | 10.777 | 10.846 | 6.71 |
| d02 | 2802 | 11452 | 4.087 | 4.077 | 4.67 |

- Scrittura dei file: 185 s in tutto.
- Tempo di WRF misurato dal flusso: 14543 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 36.2 minuti di runner.**
- **Costante: 0.64 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:18 → 2027-01-01_22:00:00.
- d02 parte alle 2027-01-01_15:00:06: prima 4.3 minuti di runner per ora, dopo 49.5.
