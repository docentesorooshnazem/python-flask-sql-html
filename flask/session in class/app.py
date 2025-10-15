from flask import Flask, render_template, session,request, redirect,url_for

app = Flask(__name__)
app.secret_key='il mio secret key'

@app.route("/", methods=["POST","GET"])
def home():
    if request.method=="POST":
        nome=request.form["nome"]
        session["utente"]=nome
        return redirect(url_for("saluto"))
    return render_template("index.html")

@app.route("/saluto")
def saluto():
    nome=session.get("utente")
    if nome:
        return render_template("saluto.html", nome=nome)
    else:
        return redirect(url_for("home"))

@app.route("/logout")
def logout():
    session.pop("utente", None)
    return "Sessione Cancellata, ritorna a <a href='/'>Home</a>"

if __name__=="__main__":
    app.run(debug=True)
