# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 13760 | 9.828 | 9.869 | 7.00 |
| d02 | 4200 | 11868 | 2.826 | 2.830 | 7.00 |
| d03 | 9600 | 7379 | 0.769 | 0.768 | 4.00 |

- Scrittura dei file: 57 s in tutto.
- Tempo di WRF misurato dal flusso: 13896 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 32.9 minuti di runner.**
- **Costante: 1.10 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_06:00:18 → 2026-12-25_13:00:00.
- d03 parte alle 2026-12-25_09:00:01: prima 12.5 minuti di runner per ora, dopo 48.0.
