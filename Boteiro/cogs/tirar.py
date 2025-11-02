import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Tirar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="tirar", description="[ADMIN] Remover fichas extras de um cargo")
    @app_commands.describe(cargo="Cargo a remover")
    @app_commands.default_permissions(administrator=True)
    async def tirar(self, interaction: discord.Interaction, cargo: discord.Role):
        if str(cargo.id) not in db.config.get('bonusRoles', {}):
            await interaction.response.send_message(
                f'O cargo **{cargo.name}** não está configurado para receber fichas extras.',
                ephemeral=True
            )
            return
        
        db.remove_bonus_role(cargo.id)
        
        await interaction.response.send_message(
            f'Cargo **{cargo.name}** removido da lista de fichas extras.',
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(Tirar(bot))
