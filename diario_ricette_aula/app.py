# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, flash, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3

app = Flask (__name__)
app.secret_key = 'supersegreto123'

def get_db_connection():
    conn=sqlite3.connect('database/diario_ricette.db')
    conn.row_factory=sqlite3.Row #per aver accesso ai dati come dictionary
    return conn

@app.route('/')
def home():
    conn=get_db_connection()
    cur=conn.execute('''
        SELECT r.titolo_ricetta, r.descrizione_ricetta, u.nome_utente, r.id_ricetta
        FROM ricetta r JOIN utente u ON r.id_autore=u.id_utente;
    ''')
    ricette=cur.fetchall()
    return render_template("home.html",ricette=ricette)

@app.route('/register', methods=['POST','GET'])
def register():
    if request.method=='POST':
        nome = request.form["nome"]
        email = request.form["email"]
        password = request.form["password"]

        # controlla se utente già presente sul db
        conn = get_db_connection()
        cur = conn.execute('''
            SELECT id_utente, nome_utente, email, password_hash FROM utente WHERE email=?
            ''',(email,))
        presente = cur.fetchone()

        if presente:
            flash(f"Utente già registrato")
            conn.close()
            return redirect(url_for('register'))

        password_hash = generate_password_hash(password)

        cur = conn.execute('''
            INSERT INTO utente (nome_utente, email, password_hash)
            VALUES (?,?,?)
        ''', (nome, email, password_hash))
        conn.commit()
        conn.close()

        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['POST','GET'])
def login():
    if request.method=='POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cur=conn.cursor()
        cur.execute('''
            SELECT id_utente, nome_utente, email, password_hash
            FROM utente
            WHERE email=?
        ''',(email,))
        utente=cur.fetchone()
        conn.close()

        if utente and check_password_hash(utente['password_hash'],password):
            session['utente']=utente['nome_utente']
            session['id_utente']=utente['id_utente']
            flash('Benvenuto/a ', utente['nome_utente'])

            return redirect(url_for('home'))
        else:
            flash('Credenziale non valido')
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

@app.route('/nuova_ricetta', methods=['POST','GET'])
def nuova_ricetta():
    if request.method=='POST':
        # inserimento dati nei form
        titolo=request.form["titolo"]
        descrizione = request.form["descrizione"]
        # dato estratto da session
        id_utente = session['id_utente']

        conn = get_db_connection()
        cur = conn.cursor()

        cur.execute('''
            INSERT INTO ricetta (titolo_ricetta,descrizione_ricetta,id_autore)
            VALUES (?,?,?)
        ''',(titolo,descrizione,id_utente))
        conn.commit()
        conn.close()
        flash('Ricetta aggiunta con successo')
        return redirect(url_for('home'))
    ricetta={'num_like':0}
    return render_template('nuova_ricetta.html', ricetta=ricetta)


@app.route('/ricetta/<int:id_ricetta>')
def dettaglio_ricetta(id_ricetta):
    
    conn=get_db_connection()
    cur=conn.cursor()

    cur.execute('''
        select u.nome_utente, r.titolo_ricetta, r.descrizione_ricetta,
        r.id_ricetta, COUNT(l.id_like) as num_like
        from ricetta r 
        JOIN utente u ON u.id_utente=r.id_autore
        LEFT JOIN 'like' l ON l.id_ricetta=r.id_ricetta
        where r.id_ricetta=?
        GROUP BY r.id_ricetta
    ''',(id_ricetta,))

    ricetta=cur.fetchone()
    conn.close()

    if ricetta is None:
        flash('Ricetta non trovata')
        return redirect(url_for('home'))
    return render_template('dettaglio_ricetta.html',ricetta=ricetta)


@app.route('/like/<int:id_ricetta>', methods=['POST'])
def toggle_like(id_ricetta):
    if 'id_utente' not in session:
        flash("Devi essere loggato per metter like")
        return redirect(url_for('login'))

    id_utente=session['id_utente']

    conn=get_db_connection()
    cur=conn.cursor()

    cur.execute(''' 
        SELECT id_like, id_utente, id_ricetta from 'like' 
        WHERE id_utente=? AND id_ricetta=?
    ''',(id_utente,id_ricetta))

    existing_like=cur.fetchone()
        
    if existing_like:
        cur.execute(''' 
            DELETE from 'like' 
            WHERE id_utente=? AND id_ricetta=?
        ''',(id_utente,id_ricetta))
    else:
        cur.execute('''
            INSERT INTO 'like' (id_utente, id_ricetta)
            VALUES (?,?)
        ''',(id_utente,id_ricetta))

    conn.commit()
    conn.close()
    return redirect(url_for('dettaglio_ricetta',id_ricetta=id_ricetta))


if __name__=="__main__":
    app.run(debug=True)
