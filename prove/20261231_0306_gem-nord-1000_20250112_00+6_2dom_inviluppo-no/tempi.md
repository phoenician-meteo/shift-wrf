# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1609 | 10991 | 6.831 | 6.869 | 8.04 |
| d02 | 3602 | 8703 | 2.416 | 2.413 | 6.00 |

- Scrittura dei file: 124 s in tutto.
- Tempo di WRF misurato dal flusso: 11086 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 22.9 minuti di runner.**
- **Costante: 0.87 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2025-01-12_06:00:18 → 2025-01-12_18:00:00.
- d02 parte alle 2025-01-12_09:00:06: prima 2.5 minuti di runner per ora, dopo 29.5.
