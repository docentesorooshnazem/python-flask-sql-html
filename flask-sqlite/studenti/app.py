from flask import Flask, render_template
import sqlite3

db='C:/Users/soroo/Documents/TalentForm/flask-sqlite/studenti/scuola.db'

app = Flask(__name__)

@app.route('/')
def home():
    conn=sqlite3.connect(db)
    
    cur=conn.cursor()

    cur.execute("SELECT * FROM studente");

    studenti=cur.fetchall()

    conn.commit()
    conn.close()
    return render_template('studenti.html', lista_studenti=studenti);


if __name__=="__main__":
    app.run(debug=True)