from flask import Flask, render_template

app = Flask(__name__);

'''
Aggiungi al template un numero accanto a ogni elemento usando
{{ loop.index }}.
Mostra un messaggio speciale se il primo o lultimo elemento
(loop.first, loop.last).
'''
@app.route("/")
def home():
    studenti=["Alice","Marco","Sonia","Maria","Alex"]
    return render_template("home.html", studenti=studenti)

if __name__=='__main__':
    app.run(debug=True)
