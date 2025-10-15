from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/gioco", methods=["POST","GET"])
def gioco():
    if request.method=="POST":
        nome = request.form["nome"]
        punteggio=int(request.form["punteggio"])
        if punteggio >= 50:
            return f"Congradulazione {nome}, hai vinto {punteggio} punti"
        else:
            return f"Bravo {nome}, hai ottenuto {punteggio} punti, riprova"
    return render_template("gioco.html")
    


if __name__=='__main__':
    app.run(port=8000, debug=True)
