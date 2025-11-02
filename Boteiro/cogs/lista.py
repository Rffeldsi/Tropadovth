import discord
from discord.ext import commands
from discord import app_commands
from database import db
from utils import format_participant_with_abbreviations

class Lista(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="lista", description="[ADMIN] Listar todos os participantes")
    @app_commands.describe(tipo="Tipo de lista")
    @app_commands.choices(tipo=[
        app_commands.Choice(name="Sem fichas", value="simples"),
        app_commands.Choice(name="Com fichas", value="detalhada")
    ])
    @app_commands.default_permissions(administrator=True)
    async def lista(
        self, 
        interaction: discord.Interaction, 
        tipo: app_commands.Choice[str] = None
    ):
        tipo_value = tipo.value if tipo else 'simples'
        participants = db.get_all_participants()
        
        if len(participants) == 0:
            await interaction.response.send_message(
                'Nenhum participante inscrito ainda.',
                ephemeral=True
            )
            return
        
        participants.sort(key=lambda p: p['fullName'].lower())
        
        response = ''
        
        if tipo_value == 'detalhada':
            for p in participants:
                lines = format_participant_with_abbreviations(
                    p, 
                    db.config.get('roleAbbreviations', {}),
                    db.config.get('bonusRoles', {}),
                    True
                )
                response += '\n'.join(lines) + '\n\n'
        else:
            for p in participants:
                response += f"{p['fullName']}\n"
        
        if len(response) > 2000:
            chunks = [response[i:i+1900] for i in range(0, len(response), 1900)]
            await interaction.response.send_message(chunks[0], ephemeral=True)
            for chunk in chunks[1:]:
                await interaction.followup.send(chunk, ephemeral=True)
        else:
            await interaction.response.send_message(response or 'Lista vazia', ephemeral=True)

async def setup(bot):
    await bot.add_cog(Lista(bot))
