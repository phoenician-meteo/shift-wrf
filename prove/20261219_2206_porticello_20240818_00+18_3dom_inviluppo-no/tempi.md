# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2000 | 11326 | 5.663 | 5.676 | 10.00 |
| d02 | 6000 | 9465 | 1.578 | 1.579 | 10.00 |
| d03 | 9600 | 5163 | 0.538 | 0.538 | 4.00 |

- Scrittura dei file: 78 s in tutto.
- Tempo di WRF misurato dal flusso: 11423 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 18.9 minuti di runner.**
- **Costante: 0.63 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2024-08-18_18:00:18 → 2024-08-19_04:00:00.
- d03 parte alle 2024-08-19_00:00:01: prima 9.0 minuti di runner per ora, dopo 33.7.
