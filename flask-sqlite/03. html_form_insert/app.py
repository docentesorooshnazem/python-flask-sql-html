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
    if request.method == "POST":
        nome = request.form["nome"]
        voto = request.form["voto"]

        conn = sqlite3.connect("database.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO studenti (nome, voto) VALUES (?, ?)", (nome, voto))
        conn.commit()
        conn.close()

        return "Dati inseriti con successo!"
    
    return render_template("inserisci.html")

if __name__ == "__main__":
    app.run(debug=True)

