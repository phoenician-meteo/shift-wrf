# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2370 | 18762 | 7.916 | 7.914 | 11.85 |
| d02 | 7111 | 14091 | 1.982 | 1.981 | 11.85 |

- Scrittura dei file: 138 s in tutto.
- Tempo di WRF misurato dal flusso: 18900 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.4 minuti di runner.**
- **Costante: 1.72 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-23_03:00:18 → 2026-12-23_14:51:00.
