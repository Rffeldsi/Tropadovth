import os
import sys
import discord
import asyncio
from flask import Flask, jsonify
from threading import Thread
from discord.ext import commands
from dotenv import load_dotenv

# Configurar codificação para UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# Carregar variáveis de ambiente
load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')
PORT = int(os.getenv('PORT', 3000))

# Verificar token
if not TOKEN:
    print('❌ Error: BOT_TOKEN não encontrado no arquivo .env')
    sys.exit(1)

# Flask app para keep-alive
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

@app.route('/health')
def health():
    try:
        return jsonify({
            'status': 'online' if bot.is_ready() else 'offline',
            'guilds': len(bot.guilds) if bot.is_ready() else 0,
            'ping': round(bot.latency * 1000, 2) if bot.is_ready() else 0
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def run_flask():
    try:
        app.run(host='0.0.0.0', port=PORT)
    except Exception as e:
        print(f'❌ Erro ao iniciar Flask: {e}')

def keep_alive():
    try:
        server = Thread(target=run_flask)
        server.daemon = True
        server.start()
    except Exception as e:
        print(f'❌ Erro no keep_alive: {e}')

# Configuração do bot
intents = discord.Intents.all()
bot = commands.Bot(
    command_prefix='/',
    intents=intents,
    help_command=None
)

# Carregar cogs
async def load_extensions():
    for filename in os.listdir('./cogs'):
        if filename.endswith('.py') and not filename.startswith('_'):
            try:
                await bot.load_extension(f'cogs.{filename[:-3]}')
                print(f'✅ Carregado: cogs.{filename[:-3]}')
            except Exception as e:
                print(f'❌ Erro ao carregar {filename}: {e}')

@bot.event
async def on_ready():
    try:
        print(f'\n🤖 Conectado como {bot.user}')
        print(f'📊 Em {len(bot.guilds)} servidor(es)')
        
        # Carregar cogs
        await load_extensions()
        
        # Sincronizar comandos
        await bot.tree.sync()
        print('✅ Comandos sincronizados\n')
        
    except Exception as e:
        print(f'❌ Erro no evento ready: {e}')

@bot.event
async def on_message(message):
    if message.author.bot:
        return
        
    try:
        from database import db
        
        # Verificar canal protegido
        if (protected_id := db.config.get('protectedChannelId')):
            if str(message.channel.id) == str(protected_id):
                await message.delete()
                return
                
        await bot.process_commands(message)
        
    except Exception as e:
        print(f'❌ Erro no processamento de mensagem: {e}')

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
    print(f'❌ Erro no comando: {error}')

def main():
    try:
        # Iniciar servidor web
        keep_alive()
        print(f'🌐 Servidor web rodando na porta {PORT}')
        
        # Iniciar bot
        bot.run(TOKEN, log_handler=None)
        
    except discord.LoginFailure:
        print('❌ Token inválido')
    except Exception as e:
        print(f'❌ Erro fatal: {e}')

if __name__ == '__main__':
    main()
