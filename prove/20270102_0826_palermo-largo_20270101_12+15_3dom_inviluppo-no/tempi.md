# Velocità di WRF sul runner

| Dominio | Passi | Secondi (somma) | Media per passo (s) | Media senza i primi 10 | Ore simulate |
|---|---|---|---|---|---|
| d01 | 1400 | 13921 | 9.944 | 9.985 | 7.00 |
| d02 | 4200 | 12063 | 2.872 | 2.877 | 7.00 |
| d03 | 9600 | 7533 | 0.785 | 0.784 | 4.00 |

- Scrittura dei file: 59 s in tutto.
- Tempo di WRF misurato dal flusso: 14097 s (comprese le tabelle di Thompson e l'avvio).
- Il tempo di un passo di d01 comprende quelli dei domini annidati: il totale è quello di d01.
- **Calcolo per ora di previsione (a regime): 33.3 minuti di runner.**
- **Costante: 1.11 µs per punto e per passo** (stima della fase 0: 3, forchetta 2-4,5, più il 20% di contorno).
- Primo e ultimo passo di d01: 2027-01-02_03:00:18 → 2027-01-02_10:00:00.
- d03 parte alle 2027-01-02_06:00:01: prima 11.9 minuti di runner per ora, dopo 49.1.
