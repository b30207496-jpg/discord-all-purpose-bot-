import random
import discord
from discord import app_commands
from discord.ext import commands

class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="8ball", description="Ask the magic 8-ball a question.")
    async def eightball(self, interaction: discord.Interaction, question: str):
        answers = ["Yes! 🎱", "Nope. 🎱", "Maybe...", "Definitely!", "Ask again later.", "It is very likely."]
        await interaction.response.send_message(f"🎱 **{question}**\n{random.choice(answers)}")

    @app_commands.command(name="coinflip", description="Flip a coin.")
    async def coinflip(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"🪙 **{random.choice(['Heads', 'Tails'])}!**")

    @app_commands.command(name="roll", description="Roll a six-sided die.")
    async def roll(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"🎲 You rolled **{random.randint(1, 6)}**!")

    @app_commands.command(name="ship", description="Calculate a fun compatibility score.")
    async def ship(self, interaction: discord.Interaction, user1: discord.User, user2: discord.User):
        score = random.randint(0, 100)
        await interaction.response.send_message(f"💘 {user1.mention} + {user2.mention} = **{score}%** compatibility!")

async def setup(bot):
    await bot.add_cog(Fun(bot))
