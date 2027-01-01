# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 13969 | 9.978 | 10.020 | 7.00 |
| d02 | 4200 | 12058 | 2.871 | 2.875 | 7.00 |
| d03 | 9600 | 7496 | 0.781 | 0.780 | 4.00 |

- Scrittura dei file: 60 s in tutto.
- Tempo di WRF misurato dal flusso: 14144 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.4 minuti di runner.**
- **Costante: 1.12 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_06:00:18 → 2027-01-02_13:00:00.
- d03 parte alle 2027-01-02_09:00:01: prima 12.5 minuti di runner per ora, dopo 48.8.
