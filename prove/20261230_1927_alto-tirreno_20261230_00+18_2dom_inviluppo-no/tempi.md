# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1394 | 14909 | 10.695 | 10.763 | 6.97 |
| d02 | 2967 | 11935 | 4.023 | 4.019 | 4.95 |

- Scrittura dei file: 172 s in tutto.
- Tempo di WRF misurato dal flusso: 15006 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.9 minuti di runner.**
- **Costante: 0.81 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-30_18:00:18 → 2026-12-31_04:00:00.
- d02 parte alle 2026-12-30_21:00:06: prima 3.7 minuti di runner per ora, dopo 48.6.
