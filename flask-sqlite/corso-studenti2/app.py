from flask import Flask, render_template
import sqlite3

db='../DB/scuola.db'

app = Flask(__name__)

@app.route('/')
def home():
    conn=sqlite3.connect(db)
    
    cur=conn.cursor()

    '''
    CREATE VIEW vw_corso_studente as
    SELECT 
    s.nome as nome,
    s.voto as voto,
    c.nome as nome_corso
    FROM studente s
    JOIN corso c ON
    s.id_corso=c.id;
    '''

    cur.execute("""
       SELECT nome, voto, nome_corso
       FROM
       vw_corso_studente;
    """);

    studenti=cur.fetchall()

    conn.commit()
    conn.close()
    return render_template('studenti.html', lista_studenti=studenti);


if __name__=="__main__":
    app.run(debug=True)
