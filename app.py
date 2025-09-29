from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# ============================
# Connexion à SQLite
# ============================
def get_db_connection():
    conn = sqlite3.connect('produits.db')
    conn.row_factory = sqlite3.Row
    return conn

# ============================
# Route racine (redirige vers /produits)
# ============================
@app.route('/')
def index():
    return redirect(url_for('produits'))

# ============================
# CRUD Categories
# ============================
@app.route('/categories')
def categories():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM categories').fetchall()
    conn.close()
    return render_template('categories.html', categories=categories)

@app.route('/categories/ajouter', methods=('GET', 'POST'))
def ajouter_categorie():
    if request.method == 'POST':
        nom = request.form['nom']
        if nom:
            conn = get_db_connection()
            conn.execute('INSERT INTO categories (nom) VALUES (?)', (nom,))
            conn.commit()
            conn.close()
            return redirect(url_for('categories'))
    return render_template('add_categorie.html')

@app.route('/categories/modifier/<int:id>', methods=('GET', 'POST'))
def modifier_categorie(id):
    conn = get_db_connection()
    categorie = conn.execute('SELECT * FROM categories WHERE id = ?', (id,)).fetchone()
    
    if request.method == 'POST':
        nom = request.form['nom']
        if nom:
            conn.execute('UPDATE categories SET nom = ? WHERE id = ?', (nom, id))
            conn.commit()
            conn.close()
            return redirect(url_for('categories'))
    
    conn.close()
    return render_template('edit_categorie.html', categorie=categorie)

@app.route('/categories/supprimer/<int:id>', methods=('POST',))
def supprimer_categorie(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM categories WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('categories'))

# ============================
# CRUD Produits
# ============================
@app.route('/produits')
def produits():
    conn = get_db_connection()
    produits = conn.execute('''
        SELECT p.id, p.nom, p.prix, p.stock, p.description, c.nom AS categorie_nom
        FROM produits p
        LEFT JOIN categories c ON p.categorie_id = c.id
    ''').fetchall()
    conn.close()
    return render_template('produits.html', produits=produits)

@app.route('/produits/ajouter', methods=('GET', 'POST'))
def ajouter_produit():
    conn = get_db_connection()
    categories = conn.execute('SELECT * FROM categories').fetchall()
    
    if request.method == 'POST':
        nom = request.form['nom']
        prix = request.form['prix']
        stock = request.form['stock']
        description = request.form['description']
        categorie_id = request.form['categorie_id']
        
        if nom and prix and stock:
            conn.execute(
                'INSERT INTO produits (nom, prix, stock, description, categorie_id) VALUES (?, ?, ?, ?, ?)',
                (nom, float(prix), int(stock), description, int(categorie_id) if categorie_id else None)
            )
            conn.commit()
            conn.close()
            return redirect(url_for('produits'))
    
    conn.close()
    return render_template('add_produit.html', categories=categories)

@app.route('/produits/modifier/<int:id>', methods=('GET', 'POST'))
def modifier_produit(id):
    conn = get_db_connection()
    produit = conn.execute('SELECT * FROM produits WHERE id = ?', (id,)).fetchone()
    categories = conn.execute('SELECT * FROM categories').fetchall()
    
    if request.method == 'POST':
        nom = request.form['nom']
        prix = request.form['prix']
        stock = request.form['stock']
        description = request.form['description']
        categorie_id = request.form['categorie_id']
        
        if nom and prix and stock:
            conn.execute(
                'UPDATE produits SET nom=?, prix=?, stock=?, description=?, categorie_id=? WHERE id=?',
                (nom, float(prix), int(stock), description, int(categorie_id) if categorie_id else None, id)
            )
            conn.commit()
            conn.close()
            return redirect(url_for('produits'))
    
    conn.close()
    return render_template('edit_produit.html', produit=produit, categories=categories)

@app.route('/produits/supprimer/<int:id>', methods=('POST',))
def supprimer_produit(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM produits WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('produits'))

# ============================
# Lancer le serveur Flask
# ============================
if __name__ == '__main__':
    app.run(debug=True)
