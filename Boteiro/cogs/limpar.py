import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Limpar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="limpar", description="[ADMIN] Limpar inscrições e mensagens")
    @app_commands.default_permissions(administrator=True)
    async def limpar(self, interaction: discord.Interaction):
        view = ConfirmView(interaction)
        await interaction.response.send_message(
            '**Atenção!**\n\n• **Confirmar limpeza**: Remove inscrições e mensagens, mantém configurações (hashtag, cargos)\n• **Apagar tudo**: Remove tudo, incluindo configurações',
            view=view,
            ephemeral=True
        )

class ConfirmView(discord.ui.View):
    def __init__(self, original_interaction):
        super().__init__(timeout=60)
        self.original_interaction = original_interaction
    
    @discord.ui.button(label="Confirmar limpeza", style=discord.ButtonStyle.danger)
    async def confirm_clean(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.original_interaction.user.id:
            await interaction.response.send_message('Apenas quem executou o comando pode confirmar.', ephemeral=True)
            return
        
        await interaction.response.defer()
        
        participants = db.get_all_participants()
        
        for p in participants:
            try:
                channel = interaction.channel
                message = await channel.fetch_message(int(p['messageId']))
                await message.delete()
            except Exception as e:
                print(f"Erro ao deletar mensagem {p['messageId']}: {e}")
        
        db.clear_participants()
        
        await interaction.edit_original_response(
            content=f'{len(participants)} inscrição(ões) removida(s). Configurações mantidas.',
            view=None
        )
    
    @discord.ui.button(label="Apagar tudo", style=discord.ButtonStyle.danger)
    async def delete_all(self, interaction: discord.Interaction, button: discord.ui.Button):
        if interaction.user.id != self.original_interaction.user.id:
            await interaction.response.send_message('Apenas quem executou o comando pode confirmar.', ephemeral=True)
            return
        
        await interaction.response.defer()
        
        participants = db.get_all_participants()
        
        for p in participants:
            try:
                channel = interaction.channel
                message = await channel.fetch_message(int(p['messageId']))
                await message.delete()
            except Exception as e:
                print(f"Erro ao deletar mensagem {p['messageId']}: {e}")
        
        db.clear_all()
        
        await interaction.edit_original_response(
            content='Todas as inscrições e configurações foram apagadas.',
            view=None
        )

async def setup(bot):
    await bot.add_cog(Limpar(bot))
