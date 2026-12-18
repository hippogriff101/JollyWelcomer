import os, logging
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

load_dotenv()

log = logging.getLogger("freddie-welcomer")
app = App(token=os.getenv("SLACK_BOT_TOKEN"))
public_channel = "C0A38C6LZL5"

@app.event("message")
def handle_other_messages():
    pass

@app.event("member_joined_channel")
def someone_joined(event, say):
    log.info(f"Someone joined {event.get("channel")}!")
    
    if event.get("channel") == public_channel:
        say(f"Welcome to <@U078VN0UU2K>'s castle, <@{event['user']}>!")
    else:
        pass



if __name__ == "__main__":
    handler = SocketModeHandler(app, os.getenv("SLACK_APP_TOKEN"))
    handler.start()