import os, requests, time, threading
from flask import Flask
TOKEN=os.environ["TOKEN"]
URL=f"https://api.telegram.org/bot{TOKEN}/"
app=Flask(__name__)
@app.route("/")
def home(): return "Bot ishlayapti"
words={"quiet":"tinch, jimjit","feel":"his qilmoq","relaxed":"xotirjam","develop":"rivojlantirmoq","improve":"yaxshilamoq","sharp":"aniq, tiniq","share":"ulashmoq","there":"u yerda","beautiful":"chiroyli, go'zal"}
def translate(t):
    # 1 Lingva
    for host in ["https://lingva.ml","https://lingva.thedaviddelta.com"]:
        try:
            r=requests.get(f"{host}/api/v1/en/uz/{t}",timeout=10)
            tr=r.json().get("translation","").strip()
            if tr and tr.lower()!=t: return f"{t} = {tr}"
        except Exception as e: print(e)
    # 2 LibreTranslate
    try:
        r=requests.post("https://libretranslate.com/translate",json={"q":t,"source":"en","target":"uz","format":"text"},timeout=10)
        tr=r.json().get("translatedText","").strip()
        if tr and tr.lower()!=t: return f"{t} = {tr}"
    except Exception as e: print(e)
    # 3 Google
    try:
        r=requests.get("https://translate.googleapis.com/translate_a/single",params={"client":"gtx","sl":"en","tl":"uz","dt":"t","q":t},headers={"User-Agent":"Mozilla/5.0"},timeout=10)
        tr="".join(x[0] for x in r.json()[0] if x[0]).strip()
        if tr and tr.lower()!=t: return f"{t} = {tr}"
    except Exception as e: print(e)
    return "Tarjima topilmadi, yana bir bor yozib ko'r."
def bot():
 offset=None
 while True:
  try:
   r=requests.get(URL+"getUpdates",params={"timeout":30,"offset":offset},timeout=35)
   for u in r.json().get("result",[]):
    offset=u["update_id"]+1
    m=u.get("message",{}); cid=m.get("chat",{}).get("id"); t=m.get("text","").strip().lower().strip("/")
    if not cid or not t: continue
    a="Salom! Inglizcha so'z yoz, manosi chiqadi.\nMasalan: beautiful, journey, happy" if t=="start" else (f"{t} = {words[t]}" if t in words else translate(t))
    requests.post(URL+"sendMessage",json={"chat_id":cid,"text":a})
  except Exception as e:
   print(e); time.sleep(3)
threading.Thread(target=bot,daemon=True).start()
if __name__=="__main__":
 app.run(host="0.0.0.0",port=int(os.environ.get("PORT",10000)))
