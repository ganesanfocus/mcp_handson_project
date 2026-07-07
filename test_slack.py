from slack_sdk import WebClient
import os
from dotenv import load_dotenv
_=load_dotenv()

client = WebClient(token=os.getenv("BOT_USER_TOKEN"))

response = client.conversations_list()

for channel in response["channels"]:
    print(channel["name"])