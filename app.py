from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("abiball.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS anmeldungen (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            kommt TEXT,
            personen INTEGER
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        kommt = request.form["kommt"]
        personen = request.form.get("personen", 0)

        conn = sqlite3.connect("abiball.db")
        c = conn.cursor()
        c.execute(
            "INSERT INTO anmeldungen (name, kommt, personen) VALUES (?, ?, ?)",
            (name, kommt, personen)
        )
        conn.commit()
        conn.close()

        return "Danke! Deine Antwort wurde gespeichert."

    return render_template("index.html")

@app.route("/admin")
def admin():
    conn = sqlite3.connect("abiball.db")
    c = conn.cursor()
    c.execute("SELECT * FROM anmeldungen")
    daten = c.fetchall()
    conn.close()
    return render_template("admin.html", daten=daten)

if __name__ == "__main__":
    app.run(debug=True)
