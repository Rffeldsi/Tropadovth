import discord
from discord.ext import commands
from discord import app_commands
from database import db

class Fichas(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @app_commands.command(name="fichas", description="[ADMIN] Adicionar fichas extras para um cargo")
    @app_commands.describe(
        cargo="Cargo que receberá ficha extra",
        quantidade="Quantidade de fichas extras (padrão: 1)",
        abreviacao="Abreviação para o cargo (ex: S.B, M.C)"
    )
    @app_commands.default_permissions(administrator=True)
    async def fichas(
        self, 
        interaction: discord.Interaction, 
        cargo: discord.Role,
        quantidade: int = 1,
        abreviacao: str = None
    ):
        if str(cargo.id) in db.config.get('bonusRoles', {}):
            await interaction.response.send_message(
                f'O cargo **{cargo.name}** já está configurado para receber fichas extras. Use `/tirar` para remover primeiro.',
                ephemeral=True
            )
            return
        
        db.add_bonus_role(cargo.id, cargo.name, quantidade, abreviacao)
        
        message = f'✅ Cargo **{cargo.name}** configurado! Membros com este cargo ganharão **+{quantidade} ficha{"s" if quantidade > 1 else ""}**.'
        
        if abreviacao:
            message += f'\n\n**Abreviação configurada:** {abreviacao}\nNa lista detalhada, aparecerá como: "Nome {abreviacao}"'
        
        await interaction.response.send_message(message, ephemeral=True)

async def setup(bot):
    await bot.add_cog(Fichas(bot))
