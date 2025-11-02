import discord
from discord.ext import commands
from discord import app_commands
from database import db
from utils import format_participant_with_abbreviations
import io

class Exportar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="exportar", description="[ADMIN] Exportar lista de participantes")
    @app_commands.describe(tipo="Tipo de exportação")
    @app_commands.choices(tipo=[
        app_commands.Choice(name="Sem fichas", value="simples"),
        app_commands.Choice(name="Com fichas", value="detalhada")
    ])
    @app_commands.default_permissions(administrator=True)
    async def exportar(
        self, 
        interaction: discord.Interaction, 
        tipo: app_commands.Choice[str]
    ):
        participants = db.get_all_participants()
        
        if len(participants) == 0:
            await interaction.response.send_message(
                'Nenhum participante inscrito ainda.',
                ephemeral=True
            )
            return
        
        participants.sort(key=lambda p: p['fullName'].lower())
        
        content = ''
        
        if tipo.value == 'simples':
            for p in participants:
                content += f"{p['fullName']}\n"
        else:
            for p in participants:
                lines = format_participant_with_abbreviations(
                    p, 
                    db.config.get('roleAbbreviations', {}),
                    db.config.get('bonusRoles', {}),
                    True
                )
                content += '\n'.join(lines) + '\n\n'
        
        file = discord.File(io.BytesIO(content.encode('utf-8')), filename='participantes.txt')
        
        await interaction.response.send_message(
            f'Lista exportada com {len(participants)} participante(s).',
            file=file,
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(Exportar(bot))
