import sqlite3

# Connexion a la base
conn = sqlite3.connect('produits.db')
c = conn.cursor()

# Verifier toutes les tables
c.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = c.fetchall()
print("Tables dans la base :", tables)

conn.close()
