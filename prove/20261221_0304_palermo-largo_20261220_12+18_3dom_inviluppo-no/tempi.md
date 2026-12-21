# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 14504 | 10.360 | 10.404 | 7.00 |
| d02 | 4200 | 12522 | 2.981 | 2.986 | 7.00 |
| d03 | 9600 | 7710 | 0.803 | 0.802 | 4.00 |

- Scrittura dei file: 61 s in tutto.
- Tempo di WRF misurato dal flusso: 14677 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 34.7 minuti di runner.**
- **Costante: 1.16 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_06:00:18 → 2026-12-21_13:00:00.
- d03 parte alle 2026-12-21_09:00:01: prima 13.2 minuti di runner per ora, dopo 50.5.
