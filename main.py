import requests
import time

TOKEN = "TOKENINGNI_SHU_YERGA_QOY"
URL = f"https://api.telegram.org/bot{TOKEN}/"

words = {
    "quiet": "tinch, jimjit\nMisol: It is quiet here.",
    "feel": "his qilmoq\nMisol: I feel happy.",
    "relaxed": "xotirjam, dam olgandek\nMisol: I feel relaxed.",
    "develop": "rivojlantirmoq, o'stirmoq\nMisol: Develop your skills.",
    "improve": "yaxshilamoq\nMisol: Improve your English.",
    "sharp": "aniq, tiniq\nMisol: Sharp focus.",
    "share": "ulashmoq, yubormoq\nMisol: Share the photo.",
    "there": "u yerda\nMisol: I go there every day.",
}

offset = None
print("Bot ishga tushdi")

while True:
    try:
        r = requests.get(URL + "getUpdates", params={"timeout": 30, "offset": offset}, timeout=35)
        data = r.json()
        for update in data.get("result", []):
            offset = update["update_id"] + 1
            msg = update.get("message", {})
            chat_id = msg.get("chat", {}).get("id")
            text = msg.get("text", "").strip().lower()
            if not chat_id or not text:
                continue
            if text == "/start":
                answer = "Salom! Inglizcha so'z yoz, manosi chiqadi.\nMasalan: quiet"
            elif text in words:
                answer = f"{text} = {words[text]}"
            else:
                answer = "Bu so'z hali lug'atda yo'q. Boshqa so'z yozib ko'r: quiet, feel, improve"
            requests.post(URL + "sendMessage", json={"chat_id": chat_id, "text": answer})
    except Exception as e:
        print(e)
        time.sleep(3)
