from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    utenti = ["Alice", "Marco", "Giulia", "Luca"]
    return render_template("utenti.html", lista_utenti=utenti)

if __name__ == "__main__":
    app.run(debug=True)
