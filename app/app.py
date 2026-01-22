from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "admin123":
            return "Dashboard"
        else:
            error = "Invalid credentials"
    return render_template("login.html", error=error)

@app.route("/forgot", methods=["GET", "POST"])
def forgot():
    if request.method == "POST":
        return "Password reset link sent"
    return render_template("forgot.html")
@app.route("/forgot", methods=["GET"])
def forgot_password():
    return "<h2>Forgot Password Page Loaded</h2>"

if __name__ == "__main__":
    app.run(debug=True)

