from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    nome = "Soroosh"
    return render_template("index.html", utente=nome)

@app.route("/<nome>")
def utente(nome):
    return render_template("index.html", utente=nome)

if __name__ == "__main__":
    app.run(debug=True)

