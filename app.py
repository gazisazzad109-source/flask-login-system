from flask import Flask, session, url_for, Response, redirect, request

app = Flask(__name__)
app.secret_key = "supersecret"


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session["user"] = username
            return redirect(url_for("welcome"))
        else:
            return Response("Try again", mimetype="text/plain")

    return '''
<html>
    <h1>Login</h1>

    <form method="POST">
        Username:
        <input type="text" name="username"><br>

        Password:
        <input type="password" name="password"><br>

        <input type="submit" value="Login">
    </form>
</html>
'''


@app.route("/welcome")
def welcome():
    if "user" in session:
        return f'''
<html>
    <h1>WELCOME, {session["user"]}</h1>
    <a href="{url_for('logout')}">Logout</a>
</html>
'''

    return redirect(url_for("login"))


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)