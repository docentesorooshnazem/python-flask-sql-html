from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/risultati", methods=["POST"])
def risultati():
    # Dati inviati dal form
    studenti = []
    for i in range(1, 4):  # 3 studenti
        nome = request.form.get(f"nome{i}")
        voto = request.form.get(f"voto{i}")
        # Verifica e conversione
        try:
            voto = int(voto)
        except:
            voto = 0
        studenti.append({"nome": nome, "voto": voto})
    
    return render_template("risultati.html", studenti=studenti)

if __name__ == "__main__":
    app.run(debug=True)

