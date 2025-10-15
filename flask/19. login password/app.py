from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "chiave_super_segreta"

# dati di esempio
utenti = {"mario": "1234", "lucia": "abcd"}

@app.route("/", methods=["GET", "POST"])
def login():
    errore = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        
        # verifica credenziali
        if username in utenti and utenti[username] == password:
            session["utente"] = username
            return redirect(url_for("area_riservata"))
        else:
            errore = "Username o password sbagliata!"
    
    return render_template("login.html", errore=errore)

@app.route("/area_riservata")
def area_riservata():
    if "utente" in session:
        return f"Ciao {session['utente']}, sei loggato!"
    return redirect(url_for("login"))

@app.route("/logout")
def logout():
    session.pop("utente", None)
    return redirect(url_for("login"))

if __name__=="__main__":
    app.run(debug=True)

