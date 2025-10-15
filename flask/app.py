from flask import Flask, render_template

app = Flask(__name__)

@app.route("/eta/<anni>")
def home(anni):
    try:
        anni=int(anni)
    except ValueError:
        anni=None

    return render_template("home.html", eta=anni)

if __name__=="__main__":
    app.run(debug=True)