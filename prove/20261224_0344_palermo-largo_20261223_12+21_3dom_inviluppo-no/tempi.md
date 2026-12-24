# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 13631 | 9.736 | 9.772 | 7.00 |
| d02 | 4200 | 11737 | 2.795 | 2.798 | 7.00 |
| d03 | 9600 | 7170 | 0.747 | 0.746 | 4.00 |

- Scrittura dei file: 57 s in tutto.
- Tempo di WRF misurato dal flusso: 13806 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 32.6 minuti di runner.**
- **Costante: 1.09 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-24_09:00:18 → 2026-12-24_16:00:00.
- d03 parte alle 2026-12-24_12:00:01: prima 12.6 minuti di runner per ora, dopo 47.3.
