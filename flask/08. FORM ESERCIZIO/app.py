from flask import Flask, render_template, request
app = Flask(__name__)

@app.route("/gioco", methods=["GET", "POST"])
def gioco():
    if request.method == "POST":
        nome = request.form["nome"]
        punteggio = int(request.form["punteggio"])
        if punteggio >= 50:
            return f"Bravo {nome}, hai {punteggio} punti! Hai vinto 🎉"
        else:
            return f"Coraggio {nome}, hai {punteggio} punti. Riprova 🚀"
    return render_template("gioco.html")

if __name__ == "__main__":
    app.run(debug=True)
