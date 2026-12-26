"""Synchronous Anarchy API client. Only Anarchy host is used."""
import json, secrets, time
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from .config import API_BASE, USER_AGENT
from .exceptions import APIError, AuthenticationError, NotLoggedIn
from .signing import make_headers

class Client:
    def __init__(self, device_id=None, timeout=20, api_base=API_BASE, opener=None, socket_enabled=False):
        if api_base.rstrip("/") != API_BASE:
            raise ValueError("This SDK is locked to https://api.anarchyapps.org")
        self.api = API_BASE
        self.device_id = device_id or secrets.token_hex(41).upper()
        self.timeout, self.sid, self.user_id = timeout, None, None
        self.account, self.profile = {}, {}
        self._opener = opener or urlopen
        self.socket_enabled = socket_enabled
        self._socket = None

    @property
    def authenticated(self): return bool(self.sid)

    def _request(self, method, path, *, params=None, data=None, auth=True):
        if auth and not self.sid: raise NotLoggedIn("Call login() first")
        url = self.api + path
        if params: url += ("&" if "?" in url else "?") + urlencode(params)
        body = None if data is None else json.dumps(data, separators=(",", ":"), ensure_ascii=False).encode()
        headers = make_headers(self.device_id, self.sid if auth else None, data if data is not None else None, USER_AGENT)
        req = Request(url, data=body, headers=headers, method=method.upper())
        try:
            with self._opener(req, timeout=self.timeout) as response:
                raw = response.read().decode("utf-8", "replace")
                status = getattr(response, "status", 200)
        except HTTPError as e:
            raw = e.read().decode("utf-8", "replace")
            try: payload = json.loads(raw)
            except Exception: payload = {"message": raw}
            raise APIError(e.code, payload.get("message", raw), payload)
        except URLError as e: raise APIError(0, str(e.reason)) from e
        if status < 200 or status >= 300: raise APIError(status, raw)
        if not raw: return {}
        try: return json.loads(raw)
        except json.JSONDecodeError: return {"raw": raw}

    def login(self, identifier, password=None, client_type=100):
        if not identifier: raise ValueError("identifier is required")
        if "@" not in identifier and not identifier.startswith(("+", "31")):
            self.sid = identifier
            self.account = self.get_account_info()
            self.user_id = self.account.get("uid") or self.account.get("userId")
            self.profile = self.account
            return self.account
        if not password: raise ValueError("password is required for email/phone login")
        data = {"v": 2, "deviceID": self.device_id, "clientType": client_type,
                "action": "normal", "timestamp": int(time.time()*1000)}
        if identifier.startswith("+"): data.update(phoneNumber=identifier, secret=f"0 {password}")
        else: data.update(email=identifier, secret=f"0 {password}")
        result = self._request("POST", "/auth/login", data=data, auth=False)
        self.sid = result.get("sid")
        if not self.sid: raise AuthenticationError("Login response did not contain a session id")
        self.account = result.get("account", {})
        self.profile = result.get("userProfile", {})
        self.user_id = self.account.get("uid") or self.account.get("userId")
        return result

    def get_account_info(self): return self._request("GET", "/account").get("account", {})
    def logout(self):
        result = self._request("POST", "/auth/logout", data={})
        self.sid = None; self.user_id = None
        return result
    def get_wallet_info(self): return self._request("GET", "/wallet").get("wallet", {})
    def get_wallet_history(self, start=0, size=25): return self._request("GET", "/wallet/coin/history", params={"start": start, "size": size}).get("coinHistoryList", [])
    def sub_clients(self, start=0, size=25): return self._request("GET", "/community/joined", params={"v": 1, "start": start, "size": size}).get("communityList", [])
    def get_sub_client(self, community_id):
        from .sub_client import SubClient
        return SubClient(self, str(community_id))
    def send_message(self, chat_id, message, message_type=0, reply_to=None, mention_user_ids=None):
        body = {"type": message_type, "content": message, "clientRefId": int(time.time()*1000)%1000000000,
                "attachedObject": None, "extensions": {}}
        if reply_to: body["replyMessageId"] = reply_to
        if mention_user_ids: body["mentionUserIds"] = mention_user_ids
        return self._request("POST", f"/chat/{chat_id}/message", data=body)
    def start_chat(self, user_ids, message=None, title=None):
        if isinstance(user_ids, str): user_ids = [user_ids]
        data = {"inviteeUids": user_ids, "title": title, "message": message, "timestamp": int(time.time()*1000)}
        return self._request("POST", "/chat/thread", data=data)
    def close(self):
        if self._socket:
            self._socket.close(); self._socket = None

    # Explicit unsupported methods prevent accidentally sending Amino/AltAmino routes.
    def __getattr__(self, name):
        if name.startswith(("get_", "set_", "create_", "delete_", "edit_", "join_", "leave_", "start_", "stop_", "send_", "post_", "check_", "repair_", "lottery")):
            from .exceptions import UnsupportedFeature
            raise UnsupportedFeature(f"{name} has no verified Anarchy implementation in this SDK yet")
        raise AttributeError(name)
