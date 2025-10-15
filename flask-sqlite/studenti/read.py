import sqlite3

# connessione a database scuola.db, se non esiste, creazione 
conn = sqlite3.connect("scuola.db")

# crazione di cursor
cur = conn.cursor()

#Select dati
cur.execute("""
    SELECT * FROM studente;
    """)

studenti = cur.fetchall()

s=cur.fetchall()

cur.execute("""
    SELECT * FROM corso;
""")

studenti_nuova=cur.fetchall()

print(studenti)
print(s)
print(studenti_nuova)

conn.commit()

conn.close()

