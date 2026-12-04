# APIX · понимание команд (часть 9)
import re

WHITELIST = {"OPEN_APP","CLOSE_APP","SET_VOLUME","SET_BRIGHTNESS","TOGGLE_WIFI",
             "TOGGLE_BT","PLAY_MEDIA","SAY","ASK","READ_SCREEN","TAKE_PHOTO",
             "RECORD_NOTE","SET_TIMER","STATUS","JOURNAL"}
BLACKLIST = {"DELETE_FILE","FORMAT","UNINSTALL","ROOT","SEND_SMS","MAKE_CALL",
             "CHANGE_SETTINGS_LOCKED","FACTORY_RESET"}

def _num(t):
    m = re.search(r"(\d+)", t)
    return int(m.group(1)) if m else None

def parse(text):
    t = (text or "").lower().strip()
    t = re.sub(r"\s+", " ", t)
    if t.startswith("открой"):  return {"type":"OPEN_APP","arg":t[7:].strip(),"prio":1}
    if t.startswith("закрой"):  return {"type":"CLOSE_APP","arg":t[7:].strip(),"prio":1}
    if "громкость" in t or "звук" in t: return {"type":"SET_VOLUME","arg":_num(t),"prio":2}
    if "яркость" in t:          return {"type":"SET_BRIGHTNESS","arg":_num(t),"prio":2}
    if "вай" in t or "wifi" in t: return {"type":"TOGGLE_WIFI","arg":None,"prio":2}
    if "блютуз" in t:           return {"type":"TOGGLE_BT","arg":None,"prio":2}
    if "код" in t:              return {"type":"ASK","arg":"code","prio":3}
    if "мультик" in t:          return {"type":"PLAY_MEDIA","arg":"cartoon","prio":3}
    if "игра" in t:             return {"type":"ASK","arg":"game","prio":3}
    if "статус" in t:           return {"type":"STATUS","arg":None,"prio":0}
    if "журнал" in t or "лог" in t: return {"type":"JOURNAL","arg":None,"prio":0}
    return {"type":"ASK","arg":t,"prio":9}

def route(cmd):
    if cmd["type"] in BLACKLIST:
        return {"status":"BLACKLISTED","msg":"Команда в закрытом списке."}
    if cmd["type"] not in WHITELIST:
        return {"status":"UNKNOWN","msg":"Передаю мозгу.","forward":True}
    return {"status":"OK","cmd":cmd}
