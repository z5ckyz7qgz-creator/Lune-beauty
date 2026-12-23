import os
import requests
import time

BOT_TOKEN = os.getenv("BOT_TOKEN")
API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/"

def send_message(chat_id, text):
    requests.post(API_URL + "sendMessage", data={
        "chat_id": chat_id,
        "text": text
    })

def main():
    offset = 0
    while True:
        try:
            response = requests.get(
                API_URL + "getUpdates",
                params={"offset": offset, "timeout": 30}
            ).json()

            for update in response.get("result", []):
                offset = update["update_id"] + 1
                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")

                if chat_id and message.get("text") == "/start":
                    send_message(
                        chat_id,
                        "بەخێربێیت بۆ Lune Beauty Bot 🌙\n"
                        "بۆتەکە ئامادەیە. هەنگاوی داهاتوو زیادکردنی سیستەمی کۆکردنەوەی کڕیارە."
                    )

        except Exception:
            time.sleep(5)

if __name__ == "__main__":
    main()
