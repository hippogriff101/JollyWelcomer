import os, logging, random, re
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

load_dotenv()

log = logging.getLogger("freddie-welcomer")
app = App(token=os.getenv("SLACK_BOT_TOKEN"))
public_channel = os.getenv("PUBLIC_ID")
private_channel = os.getenv("PRIVATE_ID")
admin_id = os.getenv("ADMIN")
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

@app.message(re.compile("freddie|hippogriff", re.IGNORECASE))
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
def handle_other_messages(client, message, say):
    if random.randint(1,10) == 10:
        client.reactions_add(
            channel=message["channel"],
            timestamp=message["ts"],
            name=random.choice(["clubs-icon", "clubs"])
        )
    else:
        pass

@app.command("/freddie")
def main_command(ack, command, client, respond):
    ack()
    text = command.get("text", "").strip()
    if text == "join":
        log.info(f"{command['user_id']} wants to join {private_channel}.")
        client.views_open(
            trigger_id=command["trigger_id"], 
            view={
                    "type": "modal",
                    "callback_id": "join_request",
                    "title": {"type": "plain_text", "text": "Freddie's Welcomer"},
                    "submit": {"type": "plain_text", "text": "Submit"},
                    "close": {"type": "plain_text", "text": "Cancel"},
                    "blocks": [
                        {"type": "divider"},
                        {
                            "type": "input",
                            "block_id": "reason",
                            "element": {"type": "plain_text_input", "multiline": True, "action_id": "text"},
                            "label": {"type": "plain_text", "text": "Why do you want to join #hippogriffs-tinkering?"}, #change this to your t2's name
                        },
                    ],
                }
            )
    else:
        log.info("Unknown command triggered!")
        respond(f"I'm sorry, I don't know that one! If you think something is wrong, check with <@{admin_id}>.")

@app.view("join_request")
def handle_join(ack, body, view, client):
    ack()
    user_id = body["user"]["id"]
    reason = view["state"]["values"]["reason"]["text"]["value"].replace("\n", "\n>")
    client.chat_postMessage(
        channel=admin_id,
        text=f"<@{user_id}> wants to join",
        blocks=[
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"Hey <@{admin_id}>! <@{user_id}> wants to join <#{private_channel}> because:\n>{reason}",
                },
            },
            {
                "type": "actions",
                "elements": [
                    {
                        "type": "button",
                        "style": "primary",
                        "text": {"type": "plain_text", "text": "Approve"},
                        "value": user_id,
                        "action_id": "approve_join",
                    },
                ],
            },
        ],
    )
    log.info(f"'{reason}' sent to {admin_id}.")

@app.action("approve_join")
def invitation(ack, body, client, respond):
    ack()
    user_id = body["actions"][0]["value"]
    try:
        client.conversations_invite(channel=private_channel, users=user_id)
        respond(f"Invited <@{user_id}> to <#{private_channel}>!")
    except SlackApiError as e:
        if e.response["error"] == "already_in_channel":
            respond(f"<@{user_id}> is already in <#{private_channel}>.")
        else:
            raise

@app.event("app_mention")
def pinged(ack, event, say, client):
    ack()
    log.info(f"Bot pinged by {event['user']}.")
    client.reactions_add(
        channel=event["channel"],
        timestamp=event["ts"],
        name=random.choice(emojis)
    )
    say(text = f"Heya, I'm <@{admin_id}>'s welcomer bot!\nWho are you?", thread_ts=event["ts"])

@app.event("member_joined_channel")
def someone_joined(event, say, client):
    log.info(f"{event['user']} joined {event.get('channel')}!")
    
    if event.get("channel") == public_channel:
        say(f"Welcome to <@{admin_id}>'s castle, <@{event['user']}>!")
        client.chat_postMessage(channel=admin_id, text=f"<@{event['user']}> joined <#{event.get('channel')}>!! :yay:")
    elif event.get("channel") == private_channel:
        say(f"Woah! You've graduated to <@{admin_id}>'s T2, <@{event['user']}>. Make yourself at home!")
    else:
        pass

@app.event("member_left_channel")
def someone_joined(event, client):
    log.info(f"{event['user']} left {event.get('channel')}!")
    if event.get("channel") == public_channel:
        client.chat_postMessage(channel=admin_id, text=f"<@{event['user']}> left <#{event.get('channel')}>!")
    elif event.get("channel") == private_channel:
        client.chat_postMessage(channel=admin_id, text=f"<@{event['user']}> left <#{event.get('channel')}>!")
    else:
        pass

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.getenv("SLACK_APP_TOKEN"))
    log.info("Bot awake!")
    app.client.chat_postMessage(channel=admin_id, text="The bot is awake and ready for service!")    
    handler.start()