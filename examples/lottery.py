import os
from anarchy_dorks import Client

client = Client()
try:
    client.login(os.environ["ANARCHY_EMAIL"], os.environ["ANARCHY_PASSWORD"])
    community_id = os.environ["ANARCHY_COMMUNITY_ID"]
    sub = client.get_sub_client(community_id)
    print("Check-in:", sub.check_in())
    print("Lottery:", sub.lottery())
finally:
    if client.authenticated:
        client.logout()
