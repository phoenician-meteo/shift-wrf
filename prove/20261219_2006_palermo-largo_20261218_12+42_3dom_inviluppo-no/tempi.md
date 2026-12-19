# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 13744 | 9.817 | 9.859 | 7.00 |
| d02 | 4200 | 11861 | 2.824 | 2.829 | 7.00 |
| d03 | 9600 | 7375 | 0.768 | 0.768 | 4.00 |

- Scrittura dei file: 60 s in tutto.
- Tempo di WRF misurato dal flusso: 13919 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 32.9 minuti di runner.**
- **Costante: 1.10 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-20_06:00:18 → 2026-12-20_13:00:00.
- d03 parte alle 2026-12-20_09:00:01: prima 11.9 minuti di runner per ora, dopo 48.3.
