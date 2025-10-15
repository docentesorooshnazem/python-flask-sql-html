from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'supersegreto123'


# -------------------------------
# Funzioni database
# -------------------------------

def get_db_connection():
    conn = sqlite3.connect('database/diario_ricette.db')
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    if not os.path.exists('database/diario_ricette.db'):
        conn = get_db_connection()
        with open('database/schema.sql', 'r', encoding='utf-8') as f:
            conn.executescript(f.read())
        conn.commit()
        conn.close()
        print("✅ Database creato con successo.")


# -------------------------------
# HOME
# -------------------------------

@app.route('/')
def home():
    conn = get_db_connection()
    ricette = conn.execute('''
        SELECT r.id_ricetta, r.titolo_ricetta, r.descrizione_ricetta,
               u.nome_utente,
               COUNT(l.id_like) AS num_likes
        FROM ricetta r
        JOIN utente u ON r.id_autore = u.id_utente
        LEFT JOIN like l ON r.id_ricetta = l.id_ricetta
        GROUP BY r.id_ricetta
        ORDER BY r.data_creazione_ricetta DESC
    ''').fetchall()
    conn.close()

    utente = session.get('utente')
    return render_template('home.html', ricette=ricette, utente=utente)


# -------------------------------
# REGISTRAZIONE
# -------------------------------

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute("SELECT * FROM utente WHERE email = ?", (email,))
        if cur.fetchone():
            flash('⚠️ Email già registrata.')
            conn.close()
            return redirect(url_for('register'))

        password_hash = generate_password_hash(password)
        cur.execute("INSERT INTO utente (nome_utente, email, password_hash) VALUES (?, ?, ?)",
                    (nome, email, password_hash))
        conn.commit()
        conn.close()
        flash('✅ Registrazione completata! Ora puoi fare login.')
        return redirect(url_for('login'))

    return render_template('register.html')


# -------------------------------
# LOGIN
# -------------------------------

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM utente WHERE email = ?", (email,))
        utente = cur.fetchone()
        conn.close()

        if utente and check_password_hash(utente['password_hash'], password):
            session['utente'] = utente['nome_utente']
            session['id_utente'] = utente['id_utente']
            flash('👋 Benvenuto, ' + utente['nome_utente'])
            return redirect(url_for('home'))
        else:
            flash('❌ Credenziali non valide.')
            return redirect(url_for('login'))

    return render_template('login.html')


# -------------------------------
# LOGOUT
# -------------------------------

@app.route('/logout')
def logout():
    session.clear()
    flash('👋 Logout effettuato con successo.')
    return redirect(url_for('home'))


# -------------------------------
# NUOVA RICETTA (solo loggati)
# -------------------------------

@app.route('/nuova_ricetta', methods=['GET', 'POST'])
def nuova_ricetta():
    if 'id_utente' not in session:
        flash('⚠️ Devi essere loggato per aggiungere una ricetta.')
        return redirect(url_for('login'))

    if request.method == 'POST':
        titolo = request.form['titolo']
        descrizione = request.form['descrizione']
        id_autore = session['id_utente']

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO ricetta (titolo_ricetta, descrizione_ricetta, id_autore) VALUES (?, ?, ?)",
            (titolo, descrizione, id_autore)
        )
        conn.commit()
        conn.close()
        flash('✅ Ricetta aggiunta con successo!')
        return redirect(url_for('home'))

    # Passiamo una ricetta fittizia con num_likes a 0
    ricetta = {'num_likes': 0}
    return render_template('nuova_ricetta.html', ricetta=ricetta)


# -------------------------------
# DETTAGLIO RICETTA
# -------------------------------

@app.route('/ricetta/<int:id_ricetta>')
def dettaglio_ricetta(id_ricetta):
    conn = get_db_connection()
    ricetta = conn.execute('''
        SELECT r.*, u.nome_utente, COUNT(l.id_like) AS num_likes
        FROM ricetta r
        JOIN utente u ON r.id_autore = u.id_utente
        LEFT JOIN like l ON r.id_ricetta = l.id_ricetta
        WHERE r.id_ricetta = ?
        GROUP BY r.id_ricetta
    ''', (id_ricetta,)).fetchone()
    conn.close()

    if ricetta is None:
        flash('❌ Ricetta non trovata.')
        return redirect(url_for('home'))

    return render_template('dettaglio_ricetta.html', ricetta=ricetta)


# -------------------------------
# METTI / TOGLI LIKE
# -------------------------------

@app.route('/like/<int:id_ricetta>', methods=['POST'])
def toggle_like(id_ricetta):
    if 'id_utente' not in session:
        flash('⚠️ Devi essere loggato per mettere like.')
        return redirect(url_for('login'))

    id_utente = session['id_utente']
    conn = get_db_connection()
    cur = conn.cursor()

    # controlla se l'utente ha già messo like
    cur.execute("SELECT * FROM like WHERE id_utente = ? AND id_ricetta = ?", (id_utente, id_ricetta))
    existing_like = cur.fetchone()

    if existing_like:
        # se esiste, lo rimuove (toggle off)
        cur.execute("DELETE FROM like WHERE id_utente = ? AND id_ricetta = ?", (id_utente, id_ricetta))
        flash('💔 Hai tolto il like.')
    else:
        # se non esiste, lo aggiunge
        cur.execute("INSERT INTO like (id_utente, id_ricetta) VALUES (?, ?)", (id_utente, id_ricetta))
        flash('❤️ Hai messo mi piace!')

    conn.commit()
    conn.close()

    return redirect(url_for('home'))

# -------------------------------
# Avvio
# -------------------------------

if __name__ == '__main__':
    app.run(debug=True)
