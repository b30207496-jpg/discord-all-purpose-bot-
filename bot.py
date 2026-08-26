import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = os.getenv("PREFIX", "!")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=PREFIX, intents=intents, help_command=None)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} ({bot.user.id})")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands.")
    except Exception as e:
        print(f"Slash-command sync failed: {e}")

@bot.tree.command(name="ping", description="Check the bot latency.")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"🏓 Pong! `{round(bot.latency * 1000)}ms`")

@bot.tree.command(name="help", description="Open the All-Purpose Bot help menu.")
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🤖 All-Purpose Bot",
        description="Choose a category below to explore the bot's commands.",
        color=discord.Color.blurple()
    )
    embed.add_field(name="🛠️ Utility", value="User/server info, avatar, say and more", inline=False)
    embed.add_field(name="🖼️ Image", value="Convert, resize, compress and QR tools", inline=False)
    embed.add_field(name="🎮 Fun", value="8ball, coinflip, roll, joke and more", inline=False)
    embed.add_field(name="🛡️ Moderation", value="Kick, ban, timeout, warn, clear, lock", inline=False)
    embed.add_field(name="👥 Community", value="Polls, suggestions, giveaways, tickets, levels", inline=False)
    await interaction.response.send_message(embed=embed, view=HelpView())

class HelpView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=120)

    @discord.ui.select(
        placeholder="Choose a command category...",
        options=[
            discord.SelectOption(label="Utility", emoji="🛠️", value="utility"),
            discord.SelectOption(label="Image", emoji="🖼️", value="image"),
            discord.SelectOption(label="Fun", emoji="🎮", value="fun"),
            discord.SelectOption(label="Moderation", emoji="🛡️", value="moderation"),
            discord.SelectOption(label="Community", emoji="👥", value="community"),
        ]
    )
    async def category(self, interaction: discord.Interaction, select: discord.ui.Select):
        commands_map = {
            "utility": ("🛠️ Utility", "`/ping` `/userinfo` `/serverinfo` `/avatar` `/say`"),
            "image": ("🖼️ Image", "`/imagine` `/convert` `/resize` `/compress` `/qr`"),
            "fun": ("🎮 Fun", "`/8ball` `/coinflip` `/roll` `/joke` `/meme` `/ship`"),
            "moderation": ("🛡️ Moderation", "`/kick` `/ban` `/timeout` `/warn` `/clear` `/lock` `/unlock`"),
            "community": ("👥 Community", "`/welcome` `/goodbye` `/poll` `/suggest` `/announce` `/giveaway` `/embed` `/ticket` `/role` `/reactionrole` `/level` `/leaderboard` `/membercount`"),
        }
        title, description = commands_map[select.values[0]]
        embed = discord.Embed(title=title, description=description, color=discord.Color.blurple())
        await interaction.response.edit_message(embed=embed, view=self)

# Load command cogs when they are added.
async def load_extensions():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py") and not filename.startswith("_"):
            try:
                await bot.load_extension(f"cogs.{filename[:-3]}")
                print(f"Loaded cogs.{filename[:-3]}")
            except Exception as e:
                print(f"Could not load cogs.{filename[:-3]}: {e}")

async def main():
    async with bot:
        await load_extensions()
        await bot.start(TOKEN)

if __name__ == "__main__":
    import asyncio
    if not TOKEN:
        raise RuntimeError("DISCORD_TOKEN is missing. Put it in your .env file.")
    asyncio.run(main())
