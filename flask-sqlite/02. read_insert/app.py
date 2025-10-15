import sqlite3
from flask import Flask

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
    return "Tabella 'studenti' creata con successo!"

@app.route("/inserisci")
def inserisci():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO studenti (nome, voto) VALUES (?, ?)", ("Pippo", 7))
    cur.execute("INSERT INTO studenti (nome, voto) VALUES ('Giovanni', 9)")
    conn.commit()
    conn.close()
    return "Dati inseriti correttamente!"

@app.route("/studenti")
def mostra_studenti():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM studenti")
    studenti = cur.fetchall()
    conn.close()
    return str(studenti)

if __name__ == "__main__":
    app.run(debug=True)

