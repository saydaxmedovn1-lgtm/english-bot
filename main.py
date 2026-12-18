import os, requests, time, threading
from flask import Flask
TOKEN=os.environ["TOKEN"]
URL=f"https://api.telegram.org/bot{TOKEN}/"
app=Flask(__name__)
@app.route("/")
def home(): return "Bot ishlayapti"
words={"quiet":"tinch, jimjit\nMisol: It is quiet here.","feel":"his qilmoq\nMisol: I feel happy.","relaxed":"xotirjam\nMisol: I feel relaxed.","develop":"rivojlantirmoq\nMisol: Develop your skills.","improve":"yaxshilamoq\nMisol: Improve your English.","sharp":"aniq, tiniq\nMisol: Sharp focus.","share":"ulashmoq\nMisol: Share the photo.","there":"u yerda\nMisol: I go there."}
def translate(t):
    try:
        r=requests.get("https://translate.googleapis.com/translate_a/single",params={"client":"gtx","sl":"en","tl":"uz","dt":"t","q":t},timeout=10)
        tr="".join(x[0] for x in r.json()[0] if x[0]).strip()
        if tr and tr.lower()!=t:
            return f"{t} = {tr}"
    except Exception as e:
        print(e)
    return "Bu so'z topilmadi. To'g'ri yozganingni tekshir."
def bot():
 offset=None
 while True:
  try:
   r=requests.get(URL+"getUpdates",params={"timeout":30,"offset":offset},timeout=35)
   for u in r.json().get("result",[]):
    offset=u["update_id"]+1
    m=u.get("message",{}); cid=m.get("chat",{}).get("id"); t=m.get("text","").strip().lower()
    if not cid or not t: continue
    a="Salom! Inglizcha so'z yoz, manosi chiqadi.\nMasalan: quiet, beautiful, journey" if t=="/start" else (f"{t} = {words[t]}" if t in words else translate(t))
    requests.post(URL+"sendMessage",json={"chat_id":cid,"text":a})
  except Exception as e:
   print(e); time.sleep(3)
threading.Thread(target=bot,daemon=True).start()
if __name__=="__main__":
 app.run(host="0.0.0.0",port=int(os.environ.get("PORT",10000)))
