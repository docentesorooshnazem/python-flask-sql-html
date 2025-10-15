from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)


def connect_db():
    db='../DB/scuola.db'
    conn=sqlite3.connect(db)
    return conn


@app.route('/inserisci', methods=['POST','GET'])
def inserisci():
    conn=connect_db()

    cur=conn.cursor()

    cur.execute("SELECT id,nome FROM corso");
    corsi=cur.fetchall()

    if request.method=="POST":
        nome = request.form["nome"]
        voto = int(request.form["voto"])
        id_corso = request.form["id_corso"]

        cur.execute('''
            INSERT INTO studente (nome,voto, id_corso) 
            VALUES (?,?,?)
            ''',(nome,voto,id_corso))

        conn.commit()
        conn.close()
        return render_template("inserisci.html",corsi=corsi, inserito=True)
    conn.commit()
    conn.close()
    return render_template("inserisci.html",corsi=corsi, inserito=False)

@app.route('/corsi')
def corsi():
    conn=connect_db()

    cur=conn.cursor()

    cur.execute("""
    select * from vw_corso_quantita;
    """)
    
    corsi=cur.fetchall()

    return render_template("corsi.html",corsi=corsi)


if __name__=="__main__":
    app.run(debug=True)
