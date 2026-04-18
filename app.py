from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def conectar():
    return sqlite3.connect("usuarios.db")

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    user = data["usuario"]
    senha = data["senha"]

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM usuarios WHERE usuario=? AND senha=?", (user, senha))
    resultado = cursor.fetchone()

    conn.close()

    if resultado:
        return jsonify({"status": "ok"})
    else:
        return jsonify({"status": "erro"})

app.run(debug=True)