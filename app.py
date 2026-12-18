import os, logging, random, re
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
emojis = [
    "freddie-working",
    "freddie-not-working",
    "freddie-silly",
    "freddie-confused",
    "freddie-sleeping",
    "freddie-depression",
    "pet-freds",
    "pet-freddie",
    "freddie-no-glasses",
    "freddie-nom-nom",
    "freddie-angry",
    "freddie-british",
    "freddie-big",
    "freddie-murder",
    "freddie-orph",
    "freddie-interested",
]

@app.message(re.compile("freddie|freds|wooof", re.IGNORECASE))
def message_reaction(message, client):
    log.info("Tracked word detected.")
    client.reactions_add(
        channel=message["channel"],
        timestamp=message["ts"],
        name=random.choice(emojis)
    )

@app.message("clubs")
def clubs_reactio (message, client):
    log.info("Tracked word detected.")
    client.reactions_add(
        channel=message["channel"],
        timestamp=message["ts"],
        name=random.choice(["clubs-icon", "clubs"])
    )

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