from flask import Flask, render_template, request
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# ---------- CONFIG DB ----------
DB_CONFIG = {
    "host": "localhost",
    "user": "sante_user",
    "password": "sante_pass",
    "database": "sante",
    "auth_plugin": "mysql_native_password"
}

def get_db_connection():
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as e:
        print("MySQL error :", e)
        return None

# ---------- ROUTES ----------
@app.route("/")
def index():
    db = get_db_connection()
    if db is None:
        return "Erreur de connexion BDD", 500
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM fiches_sante ORDER BY id DESC")
    fiches = cur.fetchall()
    cur.close()
    db.close()
    return render_template("index.html", fiches=fiches)

@app.route("/fiche_sante")
def fiche_sante():
    return render_template("fiche_sante.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        # Ici on pourrait enregistrer le message en BDD
        return render_template("contact.html", success=True)
    return render_template("contact.html", success=False)

# ---------- LANCEMENT ----------
if __name__ == "__main__":
    app.run(debug=True)