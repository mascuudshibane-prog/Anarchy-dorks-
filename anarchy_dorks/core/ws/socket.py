"""Optional Anarchy websocket transport; requires websocket-client."""
import json, threading
from urllib.parse import quote
from ..config import WS_URL
from ..exceptions import NotLoggedIn
class AnarchySocket:
    def __init__(self, client, on_event=None, on_error=None):
        self.client, self.on_event, self.on_error = client, on_event, on_error
        self.ws = None; self.thread = None; self._stop = threading.Event()
    def start(self):
        if not self.client.sid: raise NotLoggedIn("Login before opening websocket")
        try: import websocket
        except ImportError as e: raise RuntimeError("Install websocket-client to use websocket support") from e
        url = WS_URL + "?sid=" + quote(self.client.sid, safe="")
        self.ws = websocket.WebSocketApp(url, header={"Origin": "https://api.anarchyapps.org"},
            on_message=lambda ws, msg: self._message(msg), on_error=self._error)
        self.thread = threading.Thread(target=self.ws.run_forever, daemon=True); self.thread.start()
        return self
    def _message(self, raw):
        try: data = json.loads(raw)
        except Exception: data = {"raw": raw}
        if self.on_event: self.on_event(data)
    def _error(self, ws, error):
        if self.on_error: self.on_error(error)
    def send(self, payload):
        if not self.ws: raise RuntimeError("Websocket is not started")
        self.ws.send(json.dumps(payload, separators=(",", ":")))
    def close(self):
        self._stop.set()
        if self.ws: self.ws.close()
