from flask import Flask, render_template, redirect, request, url_for

app = Flask(__name__)

@app.route("/form", methods=["POST","GET"])
def form():
    if request.method=="POST":
        nome=request.form["nome"]
        return redirect(url_for("success", nome=nome))
    return render_template("form.html")

@app.route("/success/<nome>")
def success(nome):
    return f"Benvenuto {nome}! Form inviato correttamente."

if __name__=='__main__':
    app.run(debug=True)
