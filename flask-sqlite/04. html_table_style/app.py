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
    nome_inserito = None
    voto_inserito = None

    if request.method == "POST":
        nome = request.form["nome"]
        voto = request.form["voto"]

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO studenti (nome, voto) VALUES (?, ?)", (nome, voto))
        conn.commit()
        conn.close()

        messaggio = "Dati inseriti con successo!"
        nome_inserito = nome
        voto_inserito = voto

    return render_template(
        "inserisci.html",
        messaggio=messaggio,
        nome_inserito=nome_inserito,
        voto_inserito=voto_inserito
    )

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






