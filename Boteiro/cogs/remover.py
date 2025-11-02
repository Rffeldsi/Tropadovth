import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Remover(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="remover", description="[ADMIN] Remover um participante")
    @app_commands.describe(usuario="Usuário a remover")
    @app_commands.default_permissions(administrator=True)
    async def remover(self, interaction: discord.Interaction, usuario: discord.User):
        if not db.is_registered(usuario.id):
            await interaction.response.send_message(
                f'{usuario.name} não está inscrito.',
                ephemeral=True
            )
            return
        
        participant = db.get_participant(usuario.id)
        
        try:
            message = await interaction.channel.fetch_message(int(participant['messageId']))
            await message.delete()
        except Exception as e:
            print(f'Erro ao deletar mensagem: {e}')
        
        db.remove_participant(usuario.id)
        
        await interaction.response.send_message(
            f'{usuario.name} foi removido do sorteio.',
            ephemeral=True
        )

async def setup(bot):
    await bot.add_cog(Remover(bot))
