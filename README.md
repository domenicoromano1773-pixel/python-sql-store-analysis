# SQL Sales Analysis

Python script that models a small e-commerce database (customers, products, orders) using SQLite, then runs SQL queries with JOINs and aggregations to extract business insights — analyzed with pandas.

## Database Schema

Three related tables:

- **clienti** (customers): id, nome, citta
- **prodotti** (products): id, nome, prezzo
- **ordini** (orders): id, cliente_id (FK), prodotto_id (FK), quantita

`ordini` connects customers to products through foreign keys, enabling multi-table JOIN queries.

## What it does

- Creates and populates the SQLite database (`setup_database.py`)
- Runs 3 SQL queries via `sqlite3` + `pandas`:
  - Total spending per customer (JOIN across 3 tables + GROUP BY)
  - Best-selling products by quantity (JOIN + GROUP BY)
  - Customers with zero orders (LEFT JOIN + NULL check)
- Exports all results to a multi-sheet Excel report

## Key insight

The top-spending customer (Alessandro Bruno, €284.94) spent **6.2x more** than the lowest-spending customer (Martina Gallo, €45.97) — a useful signal for identifying high-value customers in a real sales dataset.

## Output

Generates `report_vendite.xlsx` with 3 sheets: spending per customer, top products, and customers without orders.

### Total Spending per Customer

| Customer | Total Spent (€) |
|---|---|
| Alessandro Bruno | 284.94 |
| Giulia Bianchi | 264.92 |
| Luca Verdi | 224.92 |
| Sara Neri | 184.94 |
| Chiara Greco | 144.97 |
| Marco Rossi | 124.96 |
| Davide Colombo | 107.95 |
| Francesco Marino | 104.97 |
| Elena Ricci | 72.95 |
| Martina Gallo | 45.97 |

### Top Selling Products

| Product | Quantity Sold |
|---|---|
| Pantaloni | 8 |
| Felpa | 8 |
| Maglietta | 7 |
| Cappello | 7 |
| Scarpe | 6 |
| Occhiali da sole | 4 |
| Guanti | 4 |
| Zaino | 3 |
| Sciarpa | 3 |
| Cintura | 1 |

### Customers Without Orders

| Customer |
|---|
| Paolo Esposito |

## How to run

```bash
pip install -r requirements.txt
python setup_database.py
python sql_analysis.py
```
