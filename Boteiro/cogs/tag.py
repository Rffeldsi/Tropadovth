import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Tag(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="tag", description="[ADMIN] Configurar verificação de tag do servidor")
    @app_commands.describe(
        acao="Ação a executar",
        texto="Texto da tag a verificar (ex: VTH, ⚡) - necessário ao ativar",
        quantidade="Quantidade de fichas que a TAG dá (padrão: 1)"
    )
    @app_commands.choices(acao=[
        app_commands.Choice(name="Ativar (ON)", value="on"),
        app_commands.Choice(name="Desativar (OFF)", value="off"),
        app_commands.Choice(name="Ver Status", value="status")
    ])
    @app_commands.default_permissions(administrator=True)
    async def tag(
        self, 
        interaction: discord.Interaction, 
        acao: app_commands.Choice[str],
        texto: str = None,
        quantidade: int = 1
    ):
        if acao.value == 'status':
            tag_quantity = db.config.get('tagQuantity', 1)
            if db.config.get('tagEnabled'):
                status = f'🟢 **Ativada** - Tag atual: **{db.config.get("serverTag")}** (+{tag_quantity} ficha(s))'
            else:
                status = '🔴 **Desativada**'
            
            await interaction.response.send_message(
                f'**Status da Verificação de Tag:**\n{status}\n\n**Como funciona:**\nQuando ativada, participantes que tiverem a tag configurada no nome ou nickname ganham +{tag_quantity} ficha(s) extra(s).',
                ephemeral=True
            )
            return
        
        if acao.value == 'on':
            if not texto:
                await interaction.response.send_message(
                    '❌ Você precisa especificar o texto da tag ao ativar.\n**Exemplo:** `/tag acao:on texto:VTH quantidade:1`',
                    ephemeral=True
                )
                return
            
            db.set_tag_enabled(True, texto, quantidade)
            
            await interaction.response.send_message(
                f'✅ **Verificação de tag ativada!**\n\n**Tag configurada:** {texto}\n**Fichas por TAG:** {quantidade}\n\nParticipantes com esta tag no nome ou nickname ganharão +{quantidade} ficha(s) extra(s).\n\n💡 Use `/atualizar` para recalcular as fichas de participantes já inscritos.',
                ephemeral=True
            )
        
        elif acao.value == 'off':
            tag_anterior = db.config.get('serverTag')
            db.set_tag_enabled(False, None)
            
            await interaction.response.send_message(
                f'🔴 **Verificação de tag desativada.**\n\nTag anterior: {tag_anterior or "Nenhuma"}\n\n💡 Use `/atualizar` para recalcular as fichas dos participantes.',
                ephemeral=True
            )

async def setup(bot):
    await bot.add_cog(Tag(bot))
