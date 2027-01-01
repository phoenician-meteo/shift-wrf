# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1784 | 15950 | 8.940 | 8.985 | 8.92 |
| d02 | 3797 | 12726 | 3.352 | 3.349 | 6.33 |

- Scrittura dei file: 159 s in tutto.
- Tempo di WRF misurato dal flusso: 16041 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 29.9 minuti di runner.**
- **Costante: 0.68 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-01_18:00:18 → 2027-01-02_04:00:00.
- d02 parte alle 2027-01-01_21:00:05: prima 3.2 minuti di runner per ora, dopo 40.4.
