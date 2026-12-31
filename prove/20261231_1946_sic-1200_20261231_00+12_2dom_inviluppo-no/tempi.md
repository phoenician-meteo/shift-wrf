# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1562 | 12443 | 7.966 | 8.010 | 9.11 |
| d02 | 3603 | 9931 | 2.756 | 2.752 | 7.01 |

- Scrittura dei file: 180 s in tutto.
- Tempo di WRF misurato dal flusso: 12534 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 22.9 minuti di runner.**
- **Costante: 0.67 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_12:00:21 → 2027-01-01_01:00:00.
- d02 parte alle 2026-12-31_15:00:06: prima 2.5 minuti di runner per ora, dopo 28.9.
