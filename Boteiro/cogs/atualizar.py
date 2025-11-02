import discord
from discord.ext import commands
from discord import app_commands
from database import db
from utils import calculate_tickets

class Atualizar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="atualizar", description="[ADMIN] Atualizar fichas de todos os participantes")
    @app_commands.default_permissions(administrator=True)
    async def atualizar(self, interaction: discord.Interaction):
        await interaction.response.defer(ephemeral=True)
        
        participants = db.get_all_participants()
        updated = 0
        
        for participant in participants:
            try:
                member = interaction.guild.get_member(int(participant['userId']))
                if member:
                    new_tickets = calculate_tickets(
                        member,
                        db.config.get('bonusRoles', {}),
                        db.config.get('tagEnabled', False),
                        db.config.get('serverTag'),
                        db.config.get('tagQuantity', 1)
                    )
                    
                    db.update_tickets(participant['userId'], new_tickets)
                    updated += 1
            except Exception as e:
                print(f"Erro ao atualizar participante {participant['userId']}: {e}")
        
        await interaction.followup.send(
            f'Fichas atualizadas para {updated} participante(s).',
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(Atualizar(bot))
