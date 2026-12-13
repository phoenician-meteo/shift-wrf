# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 3000 | 14704 | 4.901 | 4.893 | 15.00 |
| d02 | 9000 | 3022 | 0.336 | 0.335 | 15.00 |

- Scrittura dei file: 77 s in tutto.
- Tempo di WRF misurato dal flusso: 14884 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 16.3 minuti di runner.**
- **Costante: 1.68 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2026-12-15_09:00:18 → 2026-12-16_00:00:00.
