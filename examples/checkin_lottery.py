import os
from anarchy_ultimate import Client

client = Client(socket_enabled=False)
client.login(os.environ['ANARCHY_EMAIL'], os.environ['ANARCHY_PASSWORD'])
print('Wallet before:', client.get_wallet_info())
for community in client.sub_clients(start=0, size=100):
    cid = community.get('ndcId') or community.get('communityId')
    if cid is None: continue
    sub = client.get_sub_client(cid)
    try:
        print(cid, 'check-in:', sub.check_in())
    except Exception as exc:
        print(cid, 'check-in failed:', exc)
    try:
        print(cid, 'lottery:', sub.lottery())
    except Exception as exc:
        print(cid, 'lottery failed:', exc)
print('Wallet after:', client.get_wallet_info())
