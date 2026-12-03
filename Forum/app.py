from flask import Flask, render_template, request, redirect

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="forum"
)

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        cursor = db.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username =%s AND password =%s", (username, password)
        )    
        user = cursor.fetchone()

        if user:
            return redirect("/forum")
        else:
            return "Felaktigt användarnamn eller lösenord. Vänligen försök igen."

    return render_template("login.html")


@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        cursor = db.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username =%s", (username,)
        )

        if cursor.fetchone() is None:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (%s, %s)",
                (username, password)
            )
            db.commit()

            return "Konto skapades! Du kan nu logga in."
        else:
            return "Användarnamnet är redan taget. Vänligen välj ett annat."
    return render_template("signup.html")

@app.route("/forum")
def forum():
    return render_template("forum.html")

@app.route("/create_topic")
def create_topic():
    return render_template("create_topic.html")

@app.route("/topic")
def topic():
    return render_template("topic.html")

if __name__ == "__main__":
    app.run(debug=True)