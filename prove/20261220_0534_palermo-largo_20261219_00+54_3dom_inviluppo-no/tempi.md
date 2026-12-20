# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12178 | 8.698 | 8.736 | 7.00 |
| d02 | 4200 | 10570 | 2.517 | 2.521 | 7.00 |
| d03 | 9600 | 6595 | 0.687 | 0.686 | 4.00 |

- Scrittura dei file: 48 s in tutto.
- Tempo di WRF misurato dal flusso: 12330 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.1 minuti di runner.**
- **Costante: 0.97 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-21_06:00:18 → 2026-12-21_13:00:00.
- d03 parte alle 2026-12-21_09:00:01: prima 10.9 minuti di runner per ora, dopo 42.6.
