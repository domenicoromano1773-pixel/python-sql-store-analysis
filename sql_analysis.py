import sqlite3
import pandas as pd

conn = sqlite3.connect('negozio.db')

# 1. Totale speso per cliente (JOIN ordini-clienti-prodotti, GROUP BY cliente)
query1 = """
SELECT c.nome, SUM(o.quantita * p.prezzo) AS totale_speso
FROM ordini o
JOIN clienti c ON o.cliente_id = c.id
JOIN prodotti p ON o.prodotto_id = p.id
GROUP BY c.nome
ORDER BY totale_speso DESC
"""
df_spesa = pd.read_sql_query(query1, conn)
print("=== TOTALE SPESO PER CLIENTE ===")
print(df_spesa)

# 2. Prodotto più venduto (per quantità totale)
query2 = """
SELECT p.nome, SUM(o.quantita) AS quantita_totale
FROM ordini o
JOIN prodotti p ON o.prodotto_id = p.id
GROUP BY p.nome
ORDER BY quantita_totale DESC
"""
df_prodotti = pd.read_sql_query(query2, conn)
print("\n=== PRODOTTI PIÙ VENDUTI ===")
print(df_prodotti)

# 3. Clienti che non hanno mai ordinato (LEFT JOIN + NULL check)
query3 = """
SELECT c.nome
FROM clienti c
LEFT JOIN ordini o ON c.id = o.cliente_id
WHERE o.id IS NULL
"""
df_senza_ordini = pd.read_sql_query(query3, conn)
print("\n=== CLIENTI SENZA ORDINI ===")
print(df_senza_ordini)
# Esporta tutto in un unico file Excel con più fogli
with pd.ExcelWriter('report_vendite.xlsx') as writer:
    df_spesa.to_excel(writer, sheet_name='Spesa per Cliente', index=False)
    df_prodotti.to_excel(writer, sheet_name='Prodotti Venduti', index=False)
    df_senza_ordini.to_excel(writer, sheet_name='Clienti senza Ordini', index=False)

print("\nReport esportato: report_vendite.xlsx")
conn.close()