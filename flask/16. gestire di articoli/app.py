from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# memoria temporanea (lista di dizionari)
articoli = [
    {"id": 1, "titolo": "Primo articolo", "testo": "Questo il contenuto del primo articolo."}
]

@app.route("/")
def home():
    return render_template("home.html", articoli=articoli)

@app.route("/nuovo", methods=["GET", "POST"])
def nuovo():
    messaggio = None

    if request.method == "POST":
        titolo = request.form["titolo"].strip()
        testo = request.form["testo"].strip()

        # controllo titolo
        if len(titolo) < 3:
            messaggio = "Il titolo troppo corto! Inserisci almeno 3 caratteri."
        else:
            nuovo_id = len(articoli) + 1
            articoli.append({"id": nuovo_id, "titolo": titolo, "testo": testo})
            return redirect(url_for("home"))

    return render_template("nuovo.html", messaggio=messaggio)

@app.route("/articolo/<int:id>")
def articolo(id):
    # cerchiamo l'articolo
    for art in articoli:
        if art["id"] == id:
            return render_template("dettaglio.html", articolo=art)
    # se non trovato
    return "<h3>Articolo non trovato</h3>", 404

if __name__ == "__main__":
    app.run(debug=True)

