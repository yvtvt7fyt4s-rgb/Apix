# APIX · зона саморазвития (часть 9)
import os

LIMIT_BYTES = 28 * 1024 ** 3          # потолок тела
BRAIN_BYTES = int(4.7 * 1024 ** 3)    # веса мозга — LOCKED, не считаются в приросте

def usage_bytes(root):
    total = 0
    for dirpath, _, files_ in os.walk(root):
        for f in files_:
            try: total += os.path.getsize(os.path.join(dirpath, f))
            except OSError: pass
    return total

def status(root):
    used = usage_bytes(root)
    return {"used_gb": round(used / 1024**3, 2),
            "limit_gb": 28, "free_gb": round((LIMIT_BYTES - used) / 1024**3, 2),
            "brain": "LOCKED"}

def admit(size_bytes, root):
    used = usage_bytes(root)
    if used + size_bytes > LIMIT_BYTES:
        s = status(root)
        return f"ОТКАЗ: зона саморазвития заполнена. Свободно {s['free_gb']} Гб."
    return "OK"
