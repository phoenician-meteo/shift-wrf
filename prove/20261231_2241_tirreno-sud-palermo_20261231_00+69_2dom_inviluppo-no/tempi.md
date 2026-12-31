# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 16255 | 5.418 | 5.417 | 15.00 |
| d02 | 9000 | 3382 | 0.376 | 0.376 | 15.00 |

- Scrittura dei file: 85 s in tutto.
- Tempo di WRF misurato dal flusso: 16442 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 18.1 minuti di runner.**
- **Costante: 1.86 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_21:00:18 → 2027-01-03_12:00:00.
