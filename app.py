from flask import Flask, render_template, request, redirect, session, flash
import bcrypt

from database import (
    create_database,
    register_user,
    get_user
)

app = Flask(__name__)

app.secret_key = "supersecretkey"

create_database()


@app.route("/")
def index():

    if "username" in session:
        return redirect("/home")

    return redirect("/login")


# register
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"].strip()

        password = request.form["password"]

        # Basic Validation

        if username == "" or password == "":

            flash("All fields are required.")

            return redirect("/register")

        if len(password) < 8:

            flash("Password must be at least 8 characters.")

            return redirect("/register")

        hashed_password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        )

        success = register_user(
            username,
            hashed_password.decode("utf-8")
        )

        if success:

            flash("Registration successful. Please login.")

            return redirect("/login")

        else:

            flash("Username already exists.")

            return redirect("/register")

    return render_template("register.html")

# login
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"].strip()

        password = request.form["password"]

        user = get_user(username)

        if user:

            stored_password = user[2]

            if bcrypt.checkpw(
                password.encode("utf-8"),
                stored_password.encode("utf-8")
            ):

                session["username"] = username

                return redirect("/home")

        flash("Invalid username or password.")

        return redirect("/login")

    return render_template("login.html")


# //home
@app.route("/home")
def home():

    if "username" not in session:

        return redirect("/login")

    return render_template(
        "home.html",
        username=session["username"]
    )


# logout
@app.route("/logout")
def logout():

    session.clear()

    flash("Logged out successfully.")

    return redirect("/login")


if __name__ == "__main__":

    app.run(debug=True)