"""Async facade. Uses asyncio.to_thread so it works on Android/Pydroid without aiohttp."""
import asyncio
from .client import Client
class AsyncClient:
    def __init__(self, *args, **kwargs): self._client = Client(*args, **kwargs)
    def __getattr__(self, name):
        attr = getattr(self._client, name)
        if not callable(attr): return attr
        async def call(*args, **kwargs): return await asyncio.to_thread(attr, *args, **kwargs)
        return call
    @property
    def client(self): return self._client
    @property
    def sid(self): return self._client.sid
    @property
    def profile(self): return self._client.profile
    @property
    def user_id(self): return self._client.user_id
    def get_sub_client(self, community_id):
        from .async_sub_client import AsyncSubClient
        return AsyncSubClient(self, str(community_id))
    async def close(self): await asyncio.to_thread(self._client.close)
