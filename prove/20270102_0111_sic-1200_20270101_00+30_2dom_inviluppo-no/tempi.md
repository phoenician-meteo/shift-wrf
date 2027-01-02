# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1562 | 15919 | 10.192 | 10.251 | 9.11 |
| d02 | 3603 | 12838 | 3.563 | 3.558 | 7.01 |

- Scrittura dei file: 196 s in tutto.
- Tempo di WRF misurato dal flusso: 16014 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.3 minuti di runner.**
- **Costante: 0.86 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_06:00:21 → 2027-01-02_19:00:00.
- d02 parte alle 2027-01-02_09:00:06: prima 2.9 minuti di runner per ora, dopo 37.0.
