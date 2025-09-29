import sqlite3

# Cree ou ouvre la base
conn = sqlite3.connect('produits.db')
c = conn.cursor()

# Cree la table categories
c.execute('''
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL
)
''')

# Cree la table produits
c.execute('''
CREATE TABLE IF NOT EXISTS produits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prix REAL NOT NULL,
    stock INTEGER NOT NULL,
    description TEXT,
    categorie_id INTEGER,
    FOREIGN KEY (categorie_id) REFERENCES categories(id)
)
''')

conn.commit()
conn.close()
print("Base et tables crees avec succes !")
