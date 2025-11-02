import discord
from discord.ext import commands
from discord import app_commands

class Anunciar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="anunciar", description="[ADMIN] Enviar anúncio no canal")
    @app_commands.describe(
        mensagem="Texto do anúncio",
        embed="Enviar como embed estilizado",
        titulo="Título do embed (se usar embed)",
        cor="Cor do embed em hexadecimal (ex: #FF0000)",
        imagem="URL da imagem para anexar"
    )
    @app_commands.default_permissions(administrator=True)
    async def anunciar(
        self, 
        interaction: discord.Interaction, 
        mensagem: str,
        embed: bool = False,
        titulo: str = None,
        cor: str = None,
        imagem: str = None
    ):
        await interaction.response.defer(ephemeral=True)
        
        try:
            if embed:
                embed_obj = discord.Embed(description=mensagem)
                
                if titulo:
                    embed_obj.title = titulo
                if cor:
                    color_hex = cor.lstrip('#')
                    embed_obj.color = int(color_hex, 16)
                if imagem:
                    embed_obj.set_image(url=imagem)
                
                await interaction.channel.send(embed=embed_obj)
            else:
                await interaction.channel.send(mensagem)
            
            await interaction.followup.send('Anúncio enviado com sucesso!', ephemeral=True)
        
        except Exception as e:
            print(f'Erro ao enviar anúncio: {e}')
            await interaction.followup.send('Erro ao enviar o anúncio.', ephemeral=True)

async def setup(bot):
    await bot.add_cog(Anunciar(bot))
