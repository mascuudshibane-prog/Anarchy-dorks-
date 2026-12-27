import time
from .exceptions import NotLoggedIn
class SubClient:
    def __init__(self, client, community_id):
        if not client.authenticated: raise NotLoggedIn("Login before creating SubClient")
        self.client, self.comId = client, str(community_id)
    def _path(self, path): return path
    def check_in(self, tz=0):
        return self.client._request("POST", "/check-in", params={"communityId": self.comId}, data={"timezone": tz, "timestamp": int(time.time()*1000)})
    def repair_check_in(self, method=0):
        if method not in (0, 1): raise ValueError("method must be 0 (coins) or 1 (membership)")
        return self.client._request("POST", "/check-in/repair", params={"communityId": self.comId}, data={"repairMethod": "1" if method == 0 else "2", "timestamp": int(time.time()*1000)})
    def lottery(self, tz=0):
        result = self.client._request("POST", "/check-in/lottery", params={"communityId": self.comId}, data={"timezone": tz, "timestamp": int(time.time()*1000)})
        return result.get("lotteryLog", result)
    def send_message(self, chat_id, message, message_type=0, reply_to=None):
        return self.client.send_message(chat_id, message, message_type, reply_to)
    def get_wallet_info(self): return self.client.get_wallet_info()
