from flask import Flask, request
import sqlite3
import datetime

app = Flask(__name__)

def conectar():
    return sqlite3.connect("financeiro.db")

@app.route("/", methods=["GET"])
def home():
    return "Bot financeiro rodando 🟢"

@app.route("/webhook", methods=["POST"])
def webhook():
    mensagem = request.json.get("mensagem", "").lower()
    resposta = "Mensagem recebida 👍"

    if "resumo" in mensagem:
        resposta = "📊 Resumo do mês em construção"

    return {"resposta": resposta}

if __name__ == "__main__":
    app.run()
