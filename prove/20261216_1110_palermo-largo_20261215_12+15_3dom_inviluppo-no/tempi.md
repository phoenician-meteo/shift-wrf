# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 9724 | 6.946 | 6.975 | 7.00 |
| d02 | 4200 | 8439 | 2.009 | 2.012 | 7.00 |
| d03 | 9600 | 5312 | 0.553 | 0.553 | 4.00 |

- Scrittura dei file: 42 s in tutto.
- Tempo di WRF misurato dal flusso: 9825 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 23.2 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-16_03:00:18 → 2026-12-16_10:00:00.
- d03 parte alle 2026-12-16_06:00:01: prima 8.2 minuti di runner per ora, dopo 34.4.
