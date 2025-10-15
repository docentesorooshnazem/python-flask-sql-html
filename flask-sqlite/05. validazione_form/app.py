# -*- coding: utf-8 -*-

from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/crea")
def crea_tabella():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS studenti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            voto INTEGER
        )
    """)
    conn.commit()
    conn.close()
    return "Tabella 'studenti' creata con successo! Adesso Puoi inserire i dati <a href='/inserisci'> qua </a>"

@app.route("/inserisci", methods=["GET", "POST"])
def inserisci():
    messaggio = None
    errore = None

    if request.method == "POST":
        nome = request.form["nome"].strip()
        voto_str = request.form["voto"]

        # Validazione semplice
        if not nome:
            errore = "⚠️ Il nome non può essere vuoto."
        elif not voto_str.isdigit():
            errore = "⚠️ Il voto deve essere un numero intero."
        else:
            voto = int(voto_str)
            if voto < 0 or voto > 10:
                errore = "⚠️ Il voto deve essere compreso tra 0 e 10."

        # Se tutto è corretto, inserisci nel DB
        if not errore:
            conn = sqlite3.connect("database.db")
            cur = conn.cursor()
            cur.execute("INSERT INTO studenti (nome, voto) VALUES (?, ?)", (nome, voto))
            conn.commit()
            conn.close()
            messaggio = f"✅ Studente {nome} con voto {voto} inserito con successo!"

    return render_template("inserisci.html", messaggio=messaggio, errore=errore)

@app.route("/studenti")
def studenti():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM studenti")
    studenti = cur.fetchall()
    conn.close()
    return render_template("studenti.html", studenti=studenti)

if __name__ == "__main__":
    app.run(debug=True)
