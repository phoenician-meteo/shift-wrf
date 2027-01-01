# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1341 | 17638 | 13.153 | 13.241 | 6.71 |
| d02 | 2804 | 14093 | 5.026 | 5.017 | 4.67 |

- Scrittura dei file: 205 s in tutto.
- Tempo di WRF misurato dal flusso: 17734 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 44.1 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_06:00:18 → 2027-01-02_16:00:00.
- d02 parte alle 2027-01-02_09:00:06: prima 4.7 minuti di runner per ora, dopo 60.7.
