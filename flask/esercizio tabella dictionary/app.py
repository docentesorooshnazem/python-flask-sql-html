from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    utenti = {"Alice":"utente", "Marco":"amministratore",
             "Giulia":"moderatore", "Luca":"utente", 
             "Giorgio":"utente", "Alex":"NA"}
    return render_template("utenti.html", lista_utenti=utenti)

if __name__ == "__main__":
    app.run(debug=True)
