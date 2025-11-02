import discord
from discord.ext import commands
from discord import app_commands
from database import db
from utils import format_tickets_list, get_total_tickets

class Verificar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="verificar", description="Verificar seu status de inscrição")
    async def verificar(self, interaction: discord.Interaction):
        user_id = interaction.user.id
        
        if not db.is_registered(user_id):
            await interaction.response.send_message(
                'Você não está inscrito no sorteio.',
                ephemeral=True
            )
            return
        
        participant = db.get_participant(user_id)
        total_tickets = get_total_tickets(participant['tickets'])
        tickets_list = format_tickets_list(
            participant['tickets'],
            db.config.get('roleAbbreviations', {}),
            db.config.get('bonusRoles', {})
        )
        
        response = f'**Status da Inscrição**\n\n'
        response += f"Nome: {participant['fullName']}\n"
        response += f'Total de fichas: {total_tickets}\n\n'
        response += '**Fichas obtidas:**\n'
        for ticket in tickets_list:
            response += f'• {ticket}\n'
        
        await interaction.response.send_message(response, ephemeral=True)

async def setup(bot):
    await bot.add_cog(Verificar(bot))
