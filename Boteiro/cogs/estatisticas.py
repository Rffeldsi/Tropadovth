import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Estatisticas(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="estatisticas", description="[ADMIN] Ver estatísticas do sorteio")
    @app_commands.default_permissions(administrator=True)
    async def estatisticas(self, interaction: discord.Interaction):
        stats = db.get_statistics()
        
        response = '**Estatísticas do Sorteio**\n\n'
        response += f"Total de inscritos: {stats['totalParticipants']}\n"
        response += f"Total de fichas: {stats['totalTickets']}\n\n"
        
        if stats['ticketsByRole']:
            response += '**Fichas por cargo:**\n'
            for role_name, count in stats['ticketsByRole'].items():
                response += f'• {role_name}: {count} participante(s)\n'
            response += '\n'
        
        if stats['ticketsByTag'] > 0:
            response += f"Participantes com TAG: {stats['ticketsByTag']}\n"
        
        await interaction.response.send_message(response, ephemeral=True)

async def setup(bot):
    await bot.add_cog(Estatisticas(bot))
