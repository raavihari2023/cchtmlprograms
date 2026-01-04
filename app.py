from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Dummy credentials
USERNAME = "admin"
PASSWORD = "1234"

@app.route("/", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            return redirect(url_for("success"))
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)

@app.route("/success")
def success():
    return "<h2>Login Successful ✅</h2>"

if __name__ == "__main__":
    app.run(debug=True)