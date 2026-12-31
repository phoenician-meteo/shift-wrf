# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1517 | 14678 | 9.676 | 9.732 | 7.58 |
| d02 | 3332 | 11611 | 3.485 | 3.482 | 5.55 |

- Scrittura dei file: 155 s in tutto.
- Tempo di WRF misurato dal flusso: 14773 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 32.4 minuti di runner.**
- **Costante: 0.74 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_18:00:18 → 2027-01-01_04:00:00.
- d02 parte alle 2026-12-31_21:00:06: prima 3.4 minuti di runner per ora, dopo 42.7.
