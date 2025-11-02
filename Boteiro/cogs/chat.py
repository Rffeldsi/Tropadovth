import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Chat(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="chat", description="[ADMIN] Bloquear chat (apaga mensagens de não-bots)")
    @app_commands.describe(
        acao="Ação a executar",
        canal="Canal onde bloquear o chat (necessário ao ativar)"
    )
    @app_commands.choices(acao=[
        app_commands.Choice(name="ON - Ativar bloqueio", value="on"),
        app_commands.Choice(name="OFF - Desativar bloqueio", value="off"),
        app_commands.Choice(name="Status", value="status")
    ])
    @app_commands.default_permissions(administrator=True)
    async def chat(
        self, 
        interaction: discord.Interaction, 
        acao: app_commands.Choice[str],
        canal: discord.TextChannel = None
    ):
        if acao.value == 'status':
            if db.config.get('protectedChannelId'):
                channel_id = db.config['protectedChannelId']
                channel_mention = f'<#{channel_id}>'
                await interaction.response.send_message(
                    f'🟢 **Bloqueio de Chat: ON**\n\n**Canal bloqueado:** {channel_mention}\n\nTodas as mensagens de usuários (exceto bots) neste canal são automaticamente apagadas.',
                    ephemeral=True
                )
            else:
                await interaction.response.send_message(
                    '🔴 **Bloqueio de Chat: OFF**\n\nNenhum canal está bloqueado no momento.',
                    ephemeral=True
                )
            return
        
        if acao.value == 'on':
            if not canal:
                await interaction.response.send_message(
                    '❌ Você precisa especificar um canal ao ativar o bloqueio.\n**Exemplo:** `/chat acao:on canal:#canal-sorteio`',
                    ephemeral=True
                )
                return
            
            db.set_protected_channel(canal.id)
            
            await interaction.response.send_message(
                f'✅ **Bloqueio de chat ativado!**\n\n**Canal bloqueado:** {canal.mention}\n\nA partir de agora, todas as mensagens de usuários (exceto bots) neste canal serão automaticamente apagadas.',
                ephemeral=True
            )
        
        elif acao.value == 'off':
            if not db.config.get('protectedChannelId'):
                await interaction.response.send_message(
                    'O bloqueio de chat já está desativado.',
                    ephemeral=True
                )
                return
            
            old_channel_id = db.config['protectedChannelId']
            db.set_protected_channel(None)
            
            await interaction.response.send_message(
                f'🔴 **Bloqueio de chat desativado.**\n\nO canal <#{old_channel_id}> não está mais bloqueado.',
                ephemeral=True
            )

async def setup(bot):
    await bot.add_cog(Chat(bot))
