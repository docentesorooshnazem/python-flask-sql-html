import sqlite3

# connessione a database scuola.db, se non esiste, creazione 
conn = sqlite3.connect("scuola.db")

# crazione di cursor
cur = conn.cursor()

'''
corsi = [
    ('Fisica',),
    ('Psicoligia',),
    ('Chimica',)
    ]

#inserimento dati
cur.executemany("""
    INSERT INTO corsi (nome) VALUES (?)
    """,corsi)
'''

#Inserimento dati storici

cur.execute("""
    INSERT INTO studenti_nuova (nome,voto,id_corso)
    SELECT nome,voto,1 from studenti;
""")

conn.commit()

conn.close()
