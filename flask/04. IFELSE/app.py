from flask import Flask, render_template

app=Flask(__name__)

@app.route("/utente/<ruolo>")
def utente(ruolo):
    return render_template("utente.html", ruolo=ruolo)

if __name__=="__main__":
    app.run(debug=True)