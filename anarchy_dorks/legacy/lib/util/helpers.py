import hmac, hashlib, secrets, time, json

api = "https://api.anarchyapps.org"
key = "0c80556729b429d4a4d8f0c8048ab86e980413f972e0f19e375a61945e1c1e92"

def gdid() -> str:
    return secrets.token_hex(41).upper()

def gsig(d, t: str = None) -> tuple:
    t = t or str(int(time.time() * 1000))
    b = json.dumps(d, separators=(',', ':')) if isinstance(d, (dict, list)) else str(d or "")
    s = hmac.new(key.encode(), f"{t}.{b}".encode(), hashlib.sha256).hexdigest()
    return s, t

genDEVID = gdid
sign = gsig