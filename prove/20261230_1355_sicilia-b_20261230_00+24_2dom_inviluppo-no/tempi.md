# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 14752 | 11.001 | 11.074 | 6.71 |
| d02 | 2802 | 11777 | 4.203 | 4.199 | 4.67 |

- Scrittura dei file: 190 s in tutto.
- Tempo di WRF misurato dal flusso: 14843 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 36.9 minuti di runner.**
- **Costante: 0.65 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-31_00:00:18 → 2026-12-31_10:00:00.
- d02 parte alle 2026-12-31_03:00:06: prima 3.6 minuti di runner per ora, dopo 50.9.
