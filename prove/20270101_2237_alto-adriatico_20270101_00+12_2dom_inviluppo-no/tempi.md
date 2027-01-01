# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 2049 | 15279 | 7.457 | 7.488 | 11.95 |
| d02 | 5032 | 12217 | 2.428 | 2.426 | 9.78 |

- Scrittura dei file: 189 s in tutto.
- Tempo di WRF misurato dal flusso: 15374 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 21.4 minuti di runner.**
- **Costante: 0.91 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_12:00:21 → 2027-01-02_04:00:00.
- d02 parte alle 2027-01-01_15:00:06: prima 2.3 minuti di runner per ora, dopo 25.4.
