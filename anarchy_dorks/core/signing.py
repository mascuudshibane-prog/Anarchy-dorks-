import hashlib, hmac, json, time
from .config import SIGNING_KEY

def canonical_body(data):
    if data is None: return ""
    if isinstance(data, str): return data
    return json.dumps(data, separators=(",", ":"), ensure_ascii=False)

def signature(data=None, timestamp=None):
    ts = str(timestamp if timestamp is not None else int(time.time() * 1000))
    body = canonical_body(data)
    digest = hmac.new(SIGNING_KEY.encode(), f"{ts}.{body}".encode(), hashlib.sha256).hexdigest()
    return digest, ts

def make_headers(device_id, sid=None, data=None, user_agent=None):
    sig, ts = signature(data)
    headers = {"User-Agent": user_agent or "AnarchyUltimateSDK/0.1.0", "Content-Type": "application/json; charset=utf-8",
               "ndcdeviceid": device_id, "x-anarchy-timestamp": ts, "x-anarchy-signature": sig}
    if sid: headers["ndcauth"] = f"sid={sid}"
    return headers
