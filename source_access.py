# APIX · протокол источников (часть 9)
import time

_ALWAYS_ALLOWED = set()
_log = []

def ask(domain):
    if domain in _ALWAYS_ALLOWED:
        _append(domain, "AUTO_OK"); return "OK"
    _append(domain, "ASK_CARD")
    return "ASK_CARD"   # интерфейс показывает «Разрешить / Отказать»

def decide(domain, allow, always=False):
    if allow and always:
        _ALWAYS_ALLOWED.add(domain)
    _append(domain, "OK" if allow else "DENIED")
    return "OK" if allow else "DENIED"

def _append(domain, status):
    _log.append({"ts": time.strftime("%H:%M:%S"), "domain": domain, "status": status})

def journal():
    return list(_log)
