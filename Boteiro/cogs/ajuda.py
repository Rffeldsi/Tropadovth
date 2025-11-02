import discord
from discord.ext import commands
from discord import app_commands

class Ajuda(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="ajuda", description="Listar comandos disponíveis")
    async def ajuda(self, interaction: discord.Interaction):
        is_admin = interaction.user.guild_permissions.administrator
        
        response = '**Comandos Disponíveis**\n\n'
        
        response += '**Comandos Públicos:**\n'
        response += '`/inscrever` - Inscrever-se no sorteio\n'
        response += '`/verificar` - Verificar seu status de inscrição\n'
        response += '`/ajuda` - Mostrar esta mensagem\n'
        
        if is_admin:
            response += '\n**Comandos Administrativos:**\n'
            response += '`/hashtag` - Definir a hashtag oficial do sorteio\n'
            response += '`/tag` - Configurar verificação de tag do servidor\n'
            response += '`/fichas` - Adicionar fichas extras para cargos (com abreviações)\n'
            response += '`/tirar` - Remover fichas extras de cargos\n'
            response += '`/lista` - Listar todos os participantes\n'
            response += '`/exportar` - Exportar lista de participantes\n'
            response += '`/atualizar` - Atualizar fichas dos participantes\n'
            response += '`/estatisticas` - Ver estatísticas do sorteio\n'
            response += '`/limpar` - Limpar inscrições e mensagens\n'
            response += '`/remover` - Remover um participante\n'
            response += '`/blacklist` - Gerenciar lista de bloqueios\n'
            response += '`/chat` - Bloquear chat em um canal\n'
            response += '`/anunciar` - Enviar anúncio no canal\n'
        
        await interaction.response.send_message(response, ephemeral=True)

async def setup(bot):
    await bot.add_cog(Ajuda(bot))
