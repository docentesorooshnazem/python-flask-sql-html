# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "chiave_super_segreta"  # necessaria per usare session

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        nome = request.form["nome"]
        session["nome"] = nome   # salviamo nella sessione
        return redirect(url_for("saluto"))
    return render_template("home.html")

@app.route("/saluto")
def saluto():
    # controlliamo se nella sessione c’è il nome
    if "nome" in session:
        nome = session["nome"]
        return render_template("saluto.html", nome=nome)
    else:
        # se non c’è il nome, rimandiamo alla home
        return redirect(url_for("home"))

@app.route("/logout")
def logout():
    # rimuove il nome dalla sessione
    session.pop("nome", None)
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)

