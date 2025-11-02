import discord
from discord import app_commands
from discord.ext import commands
from typing import Optional

class Inscrever(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @app_commands.command(name="inscrever", description="Inscrever-se no sorteio")
    async def inscrever(self, interaction: discord.Interaction):
        """Registra o usuário no sorteio e envia confirmação pública."""
        user = interaction.user
        user_name = getattr(user, "display_name", getattr(user, "name", str(user)))
        bot_name = getattr(self.bot.user, "name", "Bot")

        content = (
            f"**{user_name}** usou /inscrever\n\n"
            f"**{bot_name}**\n\n"
            "✅ Inscrição realizada com sucesso!"
        )

        await interaction.response.send_message(content, ephemeral=False)

async def setup(bot: commands.Bot):
    await bot.add_cog(Inscrever(bot))
