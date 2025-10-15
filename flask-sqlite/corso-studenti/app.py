# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# funzione helper per ottenere connessione
def get_db_connection():
    conn = sqlite3.connect("C:/Users/soroo/Documents/TalentForm/flask-sqlite/studenti/scuola.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/inserisci", methods=["GET", "POST"])
def inserisci():
    conn = get_db_connection()
    cur = conn.cursor()

    # prendo l'elenco dei corsi per il menu a tendina
    cur.execute("SELECT * FROM corso")
    corsi = cur.fetchall()

    if request.method == "POST":
        nome = request.form.get("nome")
        voto = request.form.get("voto")
        id_corso = request.form.get("id_corso")

        # controllo dati base
        if nome and voto and id_corso:
            cur.execute(
                "INSERT INTO studente (nome, voto, id_corso) VALUES (?, ?, ?)",
                (nome, voto, id_corso)
            )
            conn.commit()
            conn.close()
            return render_template("inserisci.html", corsi=corsi, messaggio=f"Studente '{nome}' inserito con successo!")
        else:
            return render_template("inserisci.html", corsi=corsi, messaggio="Errore: tutti i campi sono obbligatori.")

    conn.close()
    return render_template("inserisci.html", corsi=corsi)
    

if __name__ == "__main__":
    app.run(debug=True)

