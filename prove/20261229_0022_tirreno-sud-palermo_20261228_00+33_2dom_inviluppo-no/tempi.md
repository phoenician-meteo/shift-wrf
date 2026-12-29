# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 11615 | 3.872 | 3.865 | 15.00 |
| d02 | 9000 | 2206 | 0.245 | 0.245 | 15.00 |

- Scrittura dei file: 61 s in tutto.
- Tempo di WRF misurato dal flusso: 11772 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 12.9 minuti di runner.**
- **Costante: 1.33 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-29_09:00:18 → 2026-12-30_00:00:00.
