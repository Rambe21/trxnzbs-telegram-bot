import os
import requests
import threading
import time
from flask import Flask

TOKEN = os.getenv("BOT_TOKEN")
API = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route("/")
def home():
    return "TRX NZBS BOT ONLINE!"

def send_message(chat_id, text):
    requests.post(
        f"{API}/sendMessage",
        json={"chat_id": chat_id, "text": text}
    )

def telegram_bot():
    offset = None

    while True:
        try:
            response = requests.get(
                f"{API}/getUpdates",
                params={"offset": offset, "timeout": 30},
                timeout=35
            ).json()

            for update in response.get("result", []):
                offset = update["update_id"] + 1

                message = update.get("message")
                if not message:
                    continue

                chat_id = message["chat"]["id"]
                text = message.get("text", "")

                if text == "/start":
                    send_message(
                        chat_id,
                        "Selamat datang di TRX NZBS BOT!\n"
                        "Bot berhasil diaktifkan."
                    )

                elif text == "/help":
                    send_message(
                        chat_id,
                        "Daftar perintah:\n"
                        "/start - Mulai bot\n"
                        "/help - Bantuan\n"
                        "/id - Lihat ID chat"
                    )

                elif text == "/id":
                    send_message(
                        chat_id,
                        f"ID Chat: {chat_id}"
                    )

        except Exception as e:
            print("Error:", e)
            time.sleep(5)

if __name__ == "__main__":
    threading.Thread(
        target=telegram_bot,
        daemon=True
    ).start()

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 10000))
    )
