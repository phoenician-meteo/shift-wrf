# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 12967 | 9.262 | 9.296 | 7.00 |
| d02 | 4200 | 11197 | 2.666 | 2.669 | 7.00 |
| d03 | 9600 | 6894 | 0.718 | 0.717 | 4.00 |

- Scrittura dei file: 54 s in tutto.
- Tempo di WRF misurato dal flusso: 13099 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 31.0 minuti di runner.**
- **Costante: 1.04 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-16_09:00:18 → 2026-12-16_16:00:00.
- d03 parte alle 2026-12-16_12:00:01: prima 11.7 minuti di runner per ora, dopo 45.2.
