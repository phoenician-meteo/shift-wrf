# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1562 | 15335 | 9.818 | 9.874 | 9.11 |
| d02 | 3603 | 12385 | 3.438 | 3.436 | 7.01 |

- Scrittura dei file: 194 s in tutto.
- Tempo di WRF misurato dal flusso: 15430 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 28.2 minuti di runner.**
- **Costante: 0.83 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_00:00:21 → 2027-01-02_13:00:00.
- d02 parte alle 2027-01-02_03:00:06: prima 2.5 minuti di runner per ora, dopo 35.8.
