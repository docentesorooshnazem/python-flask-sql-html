CREATE TABLE IF NOT EXISTS utente (
id_utente INTEGER PRIMARY KEY AUTOINCREMENT,
nome_utente TEXT NOT NULL,
email TEXT NOT NULL,
password_hash TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ricetta (
id_ricetta INTEGER PRIMARY KEY AUTOINCREMENT,
id_autore INTEGER NOT NULL,
titolo_ricetta TEXT NOT NULL,
descrizione_ricetta TEXT,
data_creazione_ricetta REAL,
FOREIGN KEY (id_autore) REFERENCES utente(id_utente)
);

CREATE TABLE IF NOT EXISTS ingrediente (
id_ingrediente INTEGER PRIMARY KEY AUTOINCREMENT,
nome_ingrediente TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ricetta_ingrediente (
id_ricetta_ingrediente INTEGER PRIMARY KEY AUTOINCREMENT,
id_ricetta INTEGER NOT NULL,
id_ingrediente INTEGER NOT NULL,
FOREIGN KEY (id_ricetta) REFERENCES ricetta(id_ricetta),
FOREIGN KEY (id_ingrediente) REFERENCES ingrediente(id_ingrediente)
);

CREATE TABLE IF NOT EXISTS 'like' (
id_like INTEGER PRIMARY KEY AUTOINCREMENT,
id_utente INTEGER NOT NULL,
id_ricetta INTEGER NOT NULL,
FOREIGN KEY (id_utente) REFERENCES utente(id_utente)
FOREIGN KEY (id_ricetta) REFERENCES ricetta(id_ricetta)
);