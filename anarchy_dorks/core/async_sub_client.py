import asyncio
class AsyncSubClient:
    def __init__(self, client, community_id): self.client, self.comId = client, str(community_id)
    async def check_in(self, tz=0): return await asyncio.to_thread(self.client.client.get_sub_client(self.comId).check_in, tz)
    async def repair_check_in(self, method=0): return await asyncio.to_thread(self.client.client.get_sub_client(self.comId).repair_check_in, method)
    async def lottery(self, tz=0): return await asyncio.to_thread(self.client.client.get_sub_client(self.comId).lottery, tz)
    async def send_message(self, chat_id, message, message_type=0, reply_to=None):
        return await asyncio.to_thread(self.client.client.send_message, chat_id, message, message_type, reply_to)
