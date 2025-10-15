import sqlite3

# connessione a database scuola.db, se non esiste, creazione 
conn = sqlite3.connect("scuola.db")

# crazione di cursor
cur = conn.cursor()

#inserimento dati
cur.execute("""
    INSERT INTO studenti (nome,voto) VALUES (?,?)
    """,('Marco',5))

conn.commit()

conn.close()
