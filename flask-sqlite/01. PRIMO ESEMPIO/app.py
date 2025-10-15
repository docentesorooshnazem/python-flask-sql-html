import sqlite3

# 1. Connessione (crea il file se non esiste)
conn = sqlite3.connect("database.db")

# 2. Creazione di un cursore per eseguire comandi SQL
cur = conn.cursor()

# 3. Esecuzione di un comando SQL
cur.execute("CREATE TABLE IF NOT EXISTS studenti (id INTEGER PRIMARY KEY, nome TEXT, voto INTEGER)")

# 4. Salvataggio delle modifiche
conn.commit()

# 5. Chiusura della connessione
conn.close()
