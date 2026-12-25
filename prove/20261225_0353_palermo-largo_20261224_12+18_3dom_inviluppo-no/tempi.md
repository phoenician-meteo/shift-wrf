# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14417 | 10.298 | 10.342 | 7.00 |
| d02 | 4200 | 12510 | 2.978 | 2.983 | 7.00 |
| d03 | 9600 | 7888 | 0.822 | 0.821 | 4.00 |

- Scrittura dei file: 59 s in tutto.
- Tempo di WRF misurato dal flusso: 14590 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 34.5 minuti di runner.**
- **Costante: 1.15 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-25_06:00:18 → 2026-12-25_13:00:00.
- d03 parte alle 2026-12-25_09:00:01: prima 12.5 minuti di runner per ora, dopo 50.7.
