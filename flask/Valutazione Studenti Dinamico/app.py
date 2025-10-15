# -*- coding: utf-8 -*-

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            n = int(request.form.get("num_std", 0))
        except ValueError:
            n = 0
        return render_template("index.html", n=n, studenti=[])
    
    # GET request → show num_std form
    return render_template("index.html", n=None, studenti=[])

@app.route("/aggiungi_studenti", methods=["POST"])
def aggiungi_studenti():
    try:
        n = int(request.form.get("n", 0))  # must match hidden input name
    except ValueError:
        n = 0
    
    studenti = []
    for i in range(1, n + 1):
        nome = request.form.get(f"nome{i}", "").strip()
        voto_raw = request.form.get(f"voto{i}", "").strip()
        try:
            voto = int(voto_raw)
        except ValueError:
            voto = None
        studenti.append({"nome": nome, "voto": voto})
    
    return render_template("risultati.html", studenti=studenti)

if __name__ == "__main__":
    app.run(debug=True)
