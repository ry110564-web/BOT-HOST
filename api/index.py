import os
from flask import Flask, request
import requests

app = Flask(__name__)

# Yeh values Vercel ke Environment Variables se aayengi
BOT_TOKEN = os.environ.get('BOT_TOKEN')
ALLOWED_USER_ID = os.environ.get('ALLOWED_USER_ID')  # Optional

TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"


@app.route('/', methods=['POST'])
def webhook():
    update = request.get_json()

    if not update or 'message' not in update:
        return 'OK', 200

    message = update['message']
    chat_id = message['chat']['id']
    user_id = message['from']['id']
    text = message.get('text', '')

    # Optional security: sirf ek specific user ko allow karein
    if ALLOWED_USER_ID and str(user_id) != str(ALLOWED_USER_ID):
        return 'OK', 200

    # Bot ka logic yahan likhein
    if text == '/start':
        reply = "Namaste! Main aapka bot hoon. Koi bhi message bhejein."
    elif text == '/help':
        reply = "Commands:\n/start - Bot shuru karein\n/help - Yeh madad message"
    else:
        reply = f"Aapne kaha: {text}"

    send_message(chat_id, reply)
    return 'OK', 200


def send_message(chat_id, text):
    url = f"{TELEGRAM_API}/sendMessage"
    payload = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'HTML'
    }
    try:
        requests.post(url, json=payload, timeout=5)
    except Exception as e:
        print(f"Error sending message: {e}")


# Vercel serverless handler
def handler(request):
    return app(request.environ, lambda *args: None)
