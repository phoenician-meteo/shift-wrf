# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1824 | 19110 | 10.477 | 10.528 | 9.12 |
| d02 | 3738 | 15218 | 4.071 | 4.069 | 6.23 |

- Scrittura dei file: 173 s in tutto.
- Tempo di WRF misurato dal flusso: 19205 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 35.1 minuti di runner.**
- **Costante: 0.80 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_00:00:18 → 2027-01-02_10:00:00.
- d02 parte alle 2027-01-02_03:00:04: prima 3.6 minuti di runner per ora, dopo 46.7.
