# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2000 | 11136 | 5.568 | 5.584 | 10.00 |
| d02 | 6000 | 9687 | 1.614 | 1.616 | 10.00 |
| d03 | 9600 | 6158 | 0.641 | 0.642 | 4.00 |

- Scrittura dei file: 71 s in tutto.
- Tempo di WRF misurato dal flusso: 11138 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 18.6 minuti di runner.**
- **Costante: 0.62 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_18:00:18 → 2024-08-19_04:00:00.
- d03 parte alle 2024-08-19_00:00:01: prima 7.0 minuti di runner per ora, dopo 35.8.
