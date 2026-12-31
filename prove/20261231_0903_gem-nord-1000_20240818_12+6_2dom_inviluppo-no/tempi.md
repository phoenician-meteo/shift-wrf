# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1609 | 9943 | 6.179 | 6.214 | 8.04 |
| d02 | 3604 | 7877 | 2.186 | 2.184 | 6.01 |

- Scrittura dei file: 117 s in tutto.
- Tempo di WRF misurato dal flusso: 10037 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 20.7 minuti di runner.**
- **Costante: 0.79 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_18:00:18 → 2024-08-19_06:00:00.
- d02 parte alle 2024-08-18_21:00:06: prima 2.0 minuti di runner per ora, dopo 26.8.
