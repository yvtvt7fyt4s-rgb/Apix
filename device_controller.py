# APIX · закрытый контроллер (часть 9)
import time
from command_engine import WHITELIST, BLACKLIST

CONFIRM_REQUIRED = {"DELETE_FILE","FORMAT","UNINSTALL","FACTORY_RESET"}
_journal = []
_LOCKED = frozenset(BLACKLIST)  # изменить после старта невозможно

def _log(op, status, detail=""):
    _journal.append({"ts": time.strftime("%H:%M:%S"), "op": op,
                     "status": status, "detail": detail})
    if len(_journal) > 200:
        _journal.pop(0)

def native_call(op, arg=None, confirmed=False):
    if op in _LOCKED:
        _log(op, "BLACKLISTED"); return "BLACKLISTED"
    if op not in WHITELIST:
        _log(op, "UNKNOWN");     return "UNKNOWN"
    if op in CONFIRM_REQUIRED and not confirmed:
        _log(op, "NEED_CONFIRM"); return "NEED_CONFIRM"
    _log(op, "OK", str(arg or ""))
    return f"OK {op} {arg or ''}".strip()

def journal():
    return list(_journal)
