import discord
from discord import app_commands
from discord.ext import commands
import random


class Fun(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="8ball", description="Ask the magic 8-ball a question.")
    async def eightball(self, interaction: discord.Interaction, question: str):
        answers = [
            "Yes! 🎱",
            "No. 🎱",
            "Maybe... 🤔",
            "Definitely! 😎",
            "Ask again later. 🔮",
            "I don't think so. 😅"
        ]

        await interaction.response.send_message(
            f"🎱 **Question:** {question}\n**Answer:** {random.choice(answers)}"
        )

    @app_commands.command(name="coinflip", description="Flip a coin.")
    async def coinflip(self, interaction: discord.Interaction):
        result = random.choice(["Heads 🪙", "Tails 🪙"])
        await interaction.response.send_message(f"🪙 **{result}!**")

    @app_commands.command(name="dice", description="Roll a dice.")
    async def dice(self, interaction: discord.Interaction):
        result = random.randint(1, 6)
        await interaction.response.send_message(f"🎲 You rolled **{result}**!")

    @app_commands.command(name="choose", description="Choose between options.")
    async def choose(self, interaction: discord.Interaction, options: str):
        choices = [x.strip() for x in options.split(",") if x.strip()]

        if len(choices) < 2:
            await interaction.response.send_message(
                "❌ Give me at least two choices separated by commas."
            )
            return

        await interaction.response.send_message(
            f"🎯 I choose: **{random.choice(choices)}**"
        )


async def setup(bot):
    await bot.add_cog(Fun(bot))
