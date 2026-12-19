# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2000 | 15553 | 7.777 | 7.794 | 10.00 |
| d02 | 6000 | 13061 | 2.177 | 2.179 | 10.00 |
| d03 | 9600 | 7181 | 0.748 | 0.748 | 4.00 |

- Scrittura dei file: 112 s in tutto.
- Tempo di WRF misurato dal flusso: 15734 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 26.0 minuti di runner.**
- **Costante: 0.87 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_18:00:18 → 2024-08-19_04:00:00.
- d03 parte alle 2024-08-19_00:00:01: prima 12.1 minuti di runner per ora, dopo 46.6.
