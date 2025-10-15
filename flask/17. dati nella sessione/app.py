from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "chiave_molto_segreta"

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        nome = request.form["nome"]
        session["utente"] = nome   # salviamo nella sessione
        return redirect(url_for("saluto"))
    return render_template("index.html")

@app.route("/saluto")
def saluto():
    nome = session.get("utente")   # recuperiamo dalla sessione
    if nome:
        return render_template("saluto.html", nome=nome)
    else:
        return redirect(url_for("home"))

@app.route("/logout")
def logout():
    session.pop("utente", None)    # rimuoviamo il dato
    return "Sessione cancellata. <a href='/'>Torna alla home</a>"

if __name__ == "__main__":
    app.run(debug=True)

