import discord
from discord import app_commands
from discord.ext import commands


class Utility(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="userinfo",
        description="Show information about a user."
    )
    async def userinfo(
        self,
        interaction: discord.Interaction,
        user: discord.Member | None = None
    ):
        user = user or interaction.user

        embed = discord.Embed(
            title=f"👤 {user.display_name}",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="Username",
            value=str(user),
            inline=False
        )

        embed.add_field(
            name="ID",
            value=str(user.id)
        )

        embed.add_field(
            name="Joined",
            value=(
                discord.utils.format_dt(user.joined_at, "R")
                if user.joined_at
                else "Unknown"
            )
        )

        embed.set_thumbnail(url=user.display_avatar.url)

        await interaction.response.send_message(embed=embed)

    @app_commands.command(
        name="serverinfo",
        description="Show information about this server."
    )
    async def serverinfo(self, interaction: discord.Interaction):
        guild = interaction.guild

        if not guild:
            await interaction.response.send_message(
                "This command must be used in a server."
            )
            return

        embed = discord.Embed(
            title=f"🏠 {guild.name}",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="Members",
            value=str(guild.member_count)
        )

        embed.add_field(
            name="Channels",
            value=str(len(guild.channels))
        )

        embed.add_field(
            name="Roles",
            value=str(len(guild.roles))
        )

        if guild.icon:
            embed.set_thumbnail(url=guild.icon.url)

        await interaction.response.send_message(embed=embed)

    @app_commands.command(
        name="avatar",
        description="Show a user's avatar."
    )
    async def avatar(
        self,
        interaction: discord.Interaction,
        user: discord.User | None = None
    ):
        user = user or interaction.user

        embed = discord.Embed(
            title=f"{user.name}'s avatar",
            color=discord.Color.blurple()
        )

        embed.set_image(url=user.display_avatar.url)

        await interaction.response.send_message(embed=embed)

    @app_commands.command(
        name="say",
        description="Make the bot send a message."
    )
    @app_commands.checks.has_permissions(manage_messages=True)
    async def say(
        self,
        interaction: discord.Interaction,
        message: str
    ):
        await interaction.response.send_message(
            "Sent.",
            ephemeral=True
        )

        await interaction.channel.send(message)


async def setup(bot):
    await bot.add_cog(Utility(bot))
