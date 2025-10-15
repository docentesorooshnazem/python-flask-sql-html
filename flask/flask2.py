from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
        <h1>Benvenuto!</h1>
        <p>Questa è la mia prima pagina Flask</p>
        <a href="/about">Vai alla pagina About</a>
    """

@app.route("/about")
def about():
    return "<h2>Pagina About</h2><p>Fatta con Flask</p>"

if __name__ == "__main__":
    app.run(debug=True)

