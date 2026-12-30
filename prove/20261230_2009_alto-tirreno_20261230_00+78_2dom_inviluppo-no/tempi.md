# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1704 | 17471 | 10.253 | 10.307 | 8.52 |
| d02 | 3732 | 13996 | 3.750 | 3.745 | 6.22 |

- Scrittura dei file: 168 s in tutto.
- Tempo di WRF misurato dal flusso: 17563 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 34.4 minuti di runner.**
- **Costante: 0.78 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_06:00:18 → 2027-01-02_16:00:00.
- d02 parte alle 2027-01-02_09:00:04: prima 3.7 minuti di runner per ora, dopo 45.1.
