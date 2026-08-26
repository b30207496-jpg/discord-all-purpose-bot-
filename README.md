# 🤖 Discord All-Purpose Bot

A GitHub-ready Discord bot combining utility, image, fun, moderation, and community features.

## Categories

- 🛠️ Utility
- 🖼️ Image
- 🎮 Fun
- 🛡️ Moderation
- 👥 Community

## Included now

### Utility
`/ping` `/userinfo` `/serverinfo` `/avatar` `/say`

### Fun
`/8ball` `/coinflip` `/roll` `/ship`

### Moderation
`/kick` `/ban` `/timeout` `/clear`

### Community
`/poll` `/suggest` `/membercount`

### Image
The project is structured so image commands can be added without changing the core bot.

## Setup

1. Create a Discord application and bot in the Discord Developer Portal.
2. Copy `.env.example` to `.env`.
3. Put your bot token in `.env`.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the bot:

```bash
python bot.py
```

Never commit `.env` or your bot token to GitHub.

## Discord permissions

Invite the bot with the permissions it needs for the moderation/community commands you enable. Keep its role below roles it should not manage.

## License

MIT
