import discord
from discord import app_commands
from discord.ext import commands


class Community(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="poll",
        description="Create a simple community poll."
    )
    @app_commands.describe(
        question="The question for the poll."
    )
    async def poll(
        self,
        interaction: discord.Interaction,
        question: str
    ):
        embed = discord.Embed(
            title="📊 Community Poll",
            description=question,
            color=discord.Color.blurple()
        )
        embed.set_footer(text=f"Poll by {interaction.user.display_name}")

        message = await interaction.channel.send(embed=embed)
        await message.add_reaction("👍")
        await message.add_reaction("👎")

        await interaction.response.send_message(
            "✅ Poll created!",
            ephemeral=True
        )

    @app_commands.command(
        name="announce",
        description="Send a community announcement."
    )
    @app_commands.describe(
        message="The announcement message."
    )
    async def announce(
        self,
        interaction: discord.Interaction,
        message: str
    ):
        embed = discord.Embed(
            title="📢 Announcement",
            description=message,
            color=discord.Color.gold()
        )
        embed.set_footer(text=f"Posted by {interaction.user.display_name}")

        await interaction.channel.send(embed=embed)

        await interaction.response.send_message(
            "✅ Announcement sent!",
            ephemeral=True
        )


async def setup(bot):
    await bot.add_cog(Community(bot))
