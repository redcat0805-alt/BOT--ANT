from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

# Você vai pegar esses 3 depois no developers.facebook.com
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "meu-token-ant")
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN", "")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID", "")

# AQUI É A PERSONALIDADE DO SEU BOT-ANT
def responder_ant(mensagem):
    mensagem = mensagem.lower()
    if "oi" in mensagem or "ola" in mensagem:
        return "Oi! Eu sou o BOT-ANT! 🐜 Que bom te ver aqui no WhatsApp!"
    elif "quem é você" in mensagem:
        return "Eu sou o BOT-ANT, criado por você!"
    else:
        return f"Você disse: {mensagem}. O ANT entendeu e tá pensando aqui..."

@app.route("/webhook", methods=["GET"])
def verificar():
    # O WhatsApp usa isso pra saber se o link é seu mesmo
    mode = request.args.get("hub.mode")
    token = request.args.get("hub.verify_token")
    challenge = request.args.get("hub.challenge")
    if mode == "subscribe" and token == VERIFY_TOKEN:
        return challenge, 200
    return "Erro", 403

@app.route("/webhook", methods=["POST"])
def receber():
    data = request.get_json()
    try:
        msg = data["entry"][0]["changes"][0]["value"]["messages"][0]
        texto = msg["text"]["body"]
        de = msg["from"]
        resposta = responder_ant(texto)

        url = f"https://graph.facebook.com/v21.0/{PHONE_NUMBER_ID}/messages"
        headers = {"Authorization": f"Bearer {WHATSAPP_TOKEN}", "Content-Type": "application/json"}
        payload = {
            "messaging_product": "whatsapp",
            "to": de,
            "type": "text",
            "text": {"body": resposta}
        }
        requests.post(url, headers=headers, json=payload)
    except Exception as e:
        print("Erro:", e)
    return jsonify({"status": "ok"}), 200

@app.route("/")
def home():
    return "BOT-ANT está online! 🐜"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
