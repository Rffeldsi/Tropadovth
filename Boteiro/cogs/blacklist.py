import discord
from discord.ext import commands
from discord import app_commands
from database import db
from datetime import datetime

class Blacklist(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="blacklist", description="[ADMIN] Gerenciar blacklist")
    @app_commands.describe(
        acao="Ação a realizar",
        usuario="Usuário (para banir/desbanir)",
        motivo="Motivo do banimento (obrigatório ao banir)"
    )
    @app_commands.choices(acao=[
        app_commands.Choice(name="Banir", value="banir"),
        app_commands.Choice(name="Desbanir", value="desbanir"),
        app_commands.Choice(name="Lista", value="lista")
    ])
    @app_commands.default_permissions(administrator=True)
    async def blacklist(
        self, 
        interaction: discord.Interaction, 
        acao: app_commands.Choice[str],
        usuario: discord.User = None,
        motivo: str = None
    ):
        if acao.value == 'lista':
            if len(db.blacklist) == 0:
                await interaction.response.send_message(
                    '📋 **Lista de Banimentos:** Vazia\n\nNenhum usuário foi banido.',
                    ephemeral=True
                )
                return
            
            response = '📋 **Lista de Banimentos:**\n\n'
            for u in db.blacklist:
                motivo_ban = u.get('reason', 'Sem motivo especificado')
                data = datetime.fromisoformat(u['addedAt']).strftime('%d/%m/%Y')
                response += f"• **{u['username']}**\n  └ ID: {u['userId']}\n  └ Motivo: {motivo_ban}\n  └ Data: {data}\n\n"
            
            await interaction.response.send_message(response, ephemeral=True)
            return
        
        if not usuario:
            await interaction.response.send_message(
                '❌ Você precisa especificar um usuário para esta ação.',
                ephemeral=True
            )
            return
        
        if acao.value == 'banir':
            if not motivo or motivo.strip() == '':
                await interaction.response.send_message(
                    '❌ Você precisa especificar um motivo para banir o usuário.\n**Exemplo:** `/blacklist acao:banir usuario:@usuario motivo:Comportamento inadequado`',
                    ephemeral=True
                )
                return
            
            if db.is_blacklisted(usuario.id):
                await interaction.response.send_message(
                    f'{usuario.name} já está banido.',
                    ephemeral=True
                )
                return
            
            db.add_to_blacklist(usuario.id, usuario.name, motivo)
            
            if db.is_registered(usuario.id):
                participant = db.get_participant(usuario.id)
                try:
                    message = await interaction.channel.fetch_message(int(participant['messageId']))
                    await message.delete()
                except Exception as e:
                    print(f'Erro ao deletar mensagem: {e}')
                db.remove_participant(usuario.id)
            
            await interaction.response.send_message(
                f'🚫 **{usuario.name}** foi banido.\n**Motivo:** {motivo}',
                ephemeral=True
            )
        
        elif acao.value == 'desbanir':
            if not db.is_blacklisted(usuario.id):
                await interaction.response.send_message(
                    f'{usuario.name} não está banido.',
                    ephemeral=True
                )
                return
            
            db.remove_from_blacklist(usuario.id)
            
            await interaction.response.send_message(
                f'✅ **{usuario.name}** foi desbanido e pode se inscrever novamente.',
                ephemeral=True
            )

async def setup(bot):
    await bot.add_cog(Blacklist(bot))
