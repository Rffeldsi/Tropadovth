import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Hashtag(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="hashtag", description="[ADMIN] Definir a hashtag oficial do sorteio")
    @app_commands.describe(hashtag="A hashtag do sorteio (ex: #Sorteio2025)")
    @app_commands.default_permissions(administrator=True)
    async def hashtag(self, interaction: discord.Interaction, hashtag: str):
        hashtag = hashtag.strip()
        
        if db.config.get('hashtagLocked'):
            await interaction.response.send_message(
                'A hashtag não pode ser alterada após o início das inscrições.',
                ephemeral=True
            )
            return
        
        db.set_hashtag(hashtag)
        
        await interaction.response.send_message(
            f'Hashtag definida como: **{hashtag}**',
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(Hashtag(bot))
