from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return "FUNCIONANDO! TO NO GAME PORRA"

@app.route("/login", methods=["POST"])
def login():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(debug=True)