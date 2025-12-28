from flask import Flask, render_template, request
import sqlite3
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            linkedin TEXT,
            phone TEXT,
            message TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        linkedin = request.form.get("linkedin")
        phone = request.form.get("phone")
        message = request.form.get("message")

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""
            INSERT INTO contacts (name, email, linkedin, phone, message)
            VALUES (?, ?, ?, ?, ?)
        """, (name, email, linkedin, phone, message))
        conn.commit()
        conn.close()

        return render_template("index.html", success=True)

    return render_template("index.html", success=False)


if __name__ == "__main__":
    app.run(debug=True)
