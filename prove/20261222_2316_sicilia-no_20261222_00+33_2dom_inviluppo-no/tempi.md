# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2361 | 18721 | 7.929 | 7.920 | 11.80 |
| d02 | 7085 | 14209 | 2.006 | 2.004 | 11.81 |

- Scrittura dei file: 133 s in tutto.
- Tempo di WRF misurato dal flusso: 18901 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.4 minuti di runner.**
- **Costante: 1.72 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-23_09:00:18 → 2026-12-23_20:48:18.
