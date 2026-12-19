# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12663 | 9.045 | 9.077 | 7.00 |
| d02 | 4200 | 10922 | 2.600 | 2.604 | 7.00 |
| d03 | 9600 | 6651 | 0.693 | 0.692 | 4.00 |

- Scrittura dei file: 55 s in tutto.
- Tempo di WRF misurato dal flusso: 12794 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 30.3 minuti di runner.**
- **Costante: 1.01 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-07-15_09:00:18 → 2026-07-15_16:00:00.
- d03 parte alle 2026-07-15_12:00:01: prima 11.3 minuti di runner per ora, dopo 44.2.
