# Freddie's Jolly Welcomer

This is a Python Slack Bot made for Day 4 of [Hack Club's Advent](https://advent.hackclub.com)! While I didn't finish this bot in the original 24 hour deadline I've still made something I'm genuinly proud of!

## Features

- Welcome message when joining both public and private personal channels

- Reactions and responces to hardcoded words / phrases _and_ app mention

- Every message has a chance of getting a random freddie emoji

- Command to request to join the Tier Two Channel with reason modle and approval button in admin's DM's

- Admin updated via DM's with the bot on joins, leaves bots status and more

- Reusablility by changing `.env` values

## How to try it out?

### Live

If you are a part of [Hack Club](https://hackclub.com) Slack head to my public personal channel, [#freddies-castle](https://hackclub.enterprise.slack.com/archives/C0AJMKSK4UW)! 

If you are between the ages of 13 and 19 you can join the Hack Club community [here](https://hackclub.com/slack)!

### Locally

1. Download project & install dependancies
```
git clone https://github.com/hippogriff101/JollyWelcomer && cd JollyWelcomer
pip install requirements.txt
cp .env.example .env
```

2. Fill in the `.env`

- Get a Slack Bot and App token then add them to the `.env`

- Find the Channel ID's of your personal and public channels

3. Run it

## Credits

This project came together with a little help from a few different places:

- The Advent Guide: Even though it’s designed for a JavaScript bot, it gave me great inspiration for how to structure things and feature ideas.

- My Friends: Thanks for keeping me company while I tried (and failed) to finish before 1am, sadly failing as I needed to go.

- Documentation & Claude: While I wrote the  majority of the code myself, various docs, google searches  and Claude helped me on a few tricky parts.
