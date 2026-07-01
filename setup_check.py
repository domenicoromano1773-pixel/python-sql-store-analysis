import sqlite3

conn = sqlite3.connect('negozio.db')
cur = conn.cursor()

# Crea le tabelle (se non esistono già)
cur.execute("""
CREATE TABLE IF NOT EXISTS clienti (
    id INTEGER PRIMARY KEY,
    nome TEXT,
    citta TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS prodotti (
    id INTEGER PRIMARY KEY,
    nome TEXT,
    prezzo REAL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS ordini (
    id INTEGER PRIMARY KEY,
    cliente_id INTEGER,
    prodotto_id INTEGER,
    quantita INTEGER,
    FOREIGN KEY (cliente_id) REFERENCES clienti(id),
    FOREIGN KEY (prodotto_id) REFERENCES prodotti(id)
)
""")

# Svuota le tabelle prima di ripopolare, evita duplicati se rilanci lo script
cur.execute("DELETE FROM ordini")
cur.execute("DELETE FROM clienti")
cur.execute("DELETE FROM prodotti")

# Popola clienti
clienti = [
    ('Marco Rossi', 'Napoli'), ('Giulia Bianchi', 'Milano'), ('Luca Verdi', 'Roma'),
    ('Sara Neri', 'Torino'), ('Davide Colombo', 'Bologna'), ('Elena Ricci', 'Firenze'),
    ('Francesco Marino', 'Palermo'), ('Chiara Greco', 'Genova'),
    ('Alessandro Bruno', 'Bari'), ('Martina Gallo', 'Catania'),
    ('Paolo Esposito','Napoli'),
]
cur.executemany("INSERT INTO clienti (nome, citta) VALUES (?, ?)", clienti)

# Popola prodotti
prodotti = [
    ('Maglietta', 19.99), ('Scarpe', 59.99), ('Cappello', 14.99), ('Zaino', 39.99),
    ('Felpa', 34.99), ('Pantaloni', 44.99), ('Sciarpa', 12.99), ('Guanti', 9.99),
    ('Occhiali da sole', 24.99), ('Cintura', 17.99)
]
cur.executemany("INSERT INTO prodotti (nome, prezzo) VALUES (?, ?)", prodotti)

# Popola ordini
ordini = [
    (1, 3, 2), (2, 1, 1), (3, 5, 4), (1, 2, 1), (4, 4, 3),
    (5, 1, 2), (6, 7, 1), (2, 6, 5), (7, 3, 1), (8, 2, 2),
    (3, 9, 1), (9, 5, 3), (10, 1, 1), (4, 8, 2), (5, 10, 1),
    (6, 3, 4), (7, 6, 2), (8, 9, 1), (9, 2, 3), (10, 7, 2),
    (1, 5, 1), (2, 8, 2), (3, 1, 3), (4, 6, 1), (5, 9, 2)
]
cur.executemany("INSERT INTO ordini (cliente_id, prodotto_id, quantita) VALUES (?, ?, ?)", ordini)

conn.commit()

# Verifica finale
cur.execute("SELECT COUNT(*) FROM clienti")
print("Clienti:", cur.fetchone()[0])
cur.execute("SELECT COUNT(*) FROM prodotti")
print("Prodotti:", cur.fetchone()[0])
cur.execute("SELECT COUNT(*) FROM ordini")
print("Ordini:", cur.fetchone()[0])

# Esporta tutto in un unico file Excel con più fogli
with pd.ExcelWriter('report_vendite.xlsx') as writer:
    df_spesa.to_excel(writer, sheet_name='Spesa per Cliente', index=False)
    df_prodotti.to_excel(writer, sheet_name='Prodotti Venduti', index=False)
    df_senza_ordini.to_excel(writer, sheet_name='Clienti senza Ordini', index=False)

print("\nReport esportato: report_vendite.xlsx")
conn.close()
