import sqlite3

# connessione a database scuola.db, se non esiste, creazione 
conn = sqlite3.connect("scuola.db")

# crazione di cursor
cur = conn.cursor()

# creazione le tabelle
cur.execute("""
    CREATE TABLE IF NOT EXISTS corso (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL
    )
""")

cur.execute("""
    CREATE TABLE IF NOT EXISTS studente (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        voto INTEGER,
        id_corso INTEGER,
        FOREIGN KEY (id_corso) REFERENCES corsi(id)
    )
""")

conn.commit()

conn.close()