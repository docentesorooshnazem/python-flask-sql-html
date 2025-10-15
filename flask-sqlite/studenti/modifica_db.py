'''
droppare la tabella studenti
rinominare la tabella studenti_nuova a 'studente'
'''

import sqlite3

conn = sqlite3.connect('scuola.db')

cur = conn.cursor()


#cur.execute("DROP TABLE IF EXISTS studenti");

#cur.execute("ALTER TABLE studenti_nuova RENAME TO studente");

cur.execute("ALTER TABLE corsi RENAME TO corso");

conn.commit()

conn.close()