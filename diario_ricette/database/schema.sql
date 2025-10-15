-- ================================
-- Diario di Ricette - schema.sql
-- ================================

DROP TABLE IF EXISTS 'like';
DROP TABLE IF EXISTS ricetta_ingrediente;
DROP TABLE IF EXISTS ingrediente;
DROP TABLE IF EXISTS ricetta;
DROP TABLE IF EXISTS utente;

-- Tabella UTENTE
CREATE TABLE utente (
    id_utente INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_utente TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
);

-- Tabella RICETTA
CREATE TABLE IF NOT EXISTS ricetta (
    id_ricetta INTEGER PRIMARY KEY AUTOINCREMENT,
    titolo_ricetta TEXT NOT NULL,
    descrizione_ricetta TEXT NOT NULL,
    data_creazione_ricetta TEXT DEFAULT CURRENT_TIMESTAMP,
    id_autore INTEGER NOT NULL,
    FOREIGN KEY (id_autore) REFERENCES utente(id_utente)
);

-- Tabella INGREDIENTE
CREATE TABLE ingrediente (
    id_ingrediente INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_ingrediente TEXT NOT NULL
);

-- Tabella RICETTA_INGREDIENTE (relazione molti-a-molti)
CREATE TABLE ricetta_ingrediente (
    id_ricetta_ingrediente INTEGER PRIMARY KEY AUTOINCREMENT,
    id_ricetta INTEGER NOT NULL,
    id_ingrediente INTEGER NOT NULL,
    FOREIGN KEY (id_ricetta) REFERENCES ricetta(id_ricetta),
    FOREIGN KEY (id_ingrediente) REFERENCES ingrediente(id_ingrediente)
);

-- Tabella LIKE (relazione molti-a-molti tra utente e ricetta)
CREATE TABLE like (
    id_like INTEGER PRIMARY KEY AUTOINCREMENT,
    id_utente INTEGER NOT NULL,
    id_ricetta INTEGER NOT NULL,
    FOREIGN KEY (id_utente) REFERENCES utente(id_utente),
    FOREIGN KEY (id_ricetta) REFERENCES ricetta(id_ricetta),
	UNIQUE(id_utente, id_ricetta) -- un utente può mettere solo un like per ricetta
);