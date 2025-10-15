# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

@app.route("/inserisci", methods=["GET", "POST"])
def inserisci():
    messaggio = None
    errore = None

    if request.method == "POST":
        nome = request.form["nome"].strip()
        voto_str = request.form["voto"]

        if not nome:
            errore = "⚠️ Il nome non può essere vuoto."
        elif not voto_str.isdigit():
            errore = "⚠️ Il voto deve essere un numero intero."
        else:
            voto = int(voto_str)
            if voto < 0 or voto > 10:
                errore = "⚠️ Il voto deve essere compreso tra 0 e 10."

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
    cur.execute("SELECT id, nome, voto FROM studenti")
    dati = cur.fetchall()
    conn.close()
    return render_template("studenti.html", studenti=dati)


@app.route("/elimina/<int:id>")
def elimina(id):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM studenti WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("studenti"))


if __name__ == "__main__":
    app.run(debug=True)

