# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 9309 | 3.103 | 3.099 | 15.00 |
| d02 | 9000 | 1855 | 0.206 | 0.206 | 15.00 |

- Scrittura dei file: 50 s in tutto.
- Tempo di WRF misurato dal flusso: 9404 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 10.3 minuti di runner.**
- **Costante: 1.06 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-14_09:00:18 → 2026-12-15_00:00:00.
