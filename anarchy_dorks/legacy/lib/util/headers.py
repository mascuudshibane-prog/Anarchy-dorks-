import time
from .helpers import gsig

sid = None
userId = None
device_id = None
key = None

class ApisHeaders:
    def __init__(self, data = None, deviceId: str = None, type: str = None):
        devId = deviceId or device_id
        ts = str(int(time.time() * 1000))
        s, ts = gsig(data, ts)

        headers = {
            "User-Agent": "Anarchy/35333 CFNetwork/3826.500.131 Darwin/24.5.0",
            "content-type": type or "application/json; charset=utf-8",
            "ndcdeviceid": devId,
            "x-anarchy-timestamp": ts,
            "x-anarchy-signature": s,
        }

        if sid: 
            headers["ndcauth"] = f"sid={sid}"

        self.headers = headers