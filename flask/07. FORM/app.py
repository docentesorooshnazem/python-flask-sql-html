from flask import request, render_template, Flask

app = Flask(__name__)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        password = request.form["password"]
        return f"Benvenuto, {user}!"
    return render_template("login.html")

if __name__=="__main__":
    app.run(debug=True)