from flask import Flask, render_template

import mysql.connector

db = mysql.connector.connect(
    host=
    user=
    password=
    database=
)

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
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