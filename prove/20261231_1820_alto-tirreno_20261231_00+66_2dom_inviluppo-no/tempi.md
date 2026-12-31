# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1374 | 13780 | 10.029 | 10.093 | 6.87 |
| d02 | 2862 | 10907 | 3.811 | 3.808 | 4.77 |

- Scrittura dei file: 165 s in tutto.
- Tempo di WRF misurato dal flusso: 13876 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.6 minuti di runner.**
- **Costante: 0.76 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_18:00:18 → 2027-01-03_04:00:00.
- d02 parte alle 2027-01-02_21:00:05: prima 3.8 minuti di runner per ora, dopo 46.4.
