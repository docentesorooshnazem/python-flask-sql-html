from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def sondaggio():
    return render_template("sondaggio.html")

@app.route("/risultato", methods=["POST"])
def risultato():
    # risposte corrette
    corrette = {
        "domanda1": "b",
        "domanda2": "a",
        "domanda3": "c"
    }

    punteggio = 0
    risposte_utente = {}

    # confrontiamo le risposte
    for domanda, corretta in corrette.items():
        risposta = request.form.get(domanda)
        risposte_utente[domanda] = risposta
        if risposta == corretta:
            punteggio += 1

    # calcoliamo il messaggio finale
    if punteggio == 3:
        messaggio = "Perfetto! Tutte corrette"
    elif punteggio == 2:
        messaggio = "Ottimo lavoro! Solo un piccolo errore"
    elif punteggio == 1:
        messaggio = "Hai preso solo una risposta giusta, riprova!"
    else:
        messaggio = "Nessuna risposta corretta... studia un po di piu"

    return render_template("risultato.html", punteggio=punteggio, risposte=risposte_utente, messaggio=messaggio)

if __name__ == "__main__":
    app.run(debug=True)

