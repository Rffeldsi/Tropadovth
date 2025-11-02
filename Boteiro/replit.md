# Bot Discord de Sorteio - Documentação do Projeto (Python)

## Visão Geral
Bot Discord desenvolvido em Python para gerenciar sorteios com sistema de fichas extras baseado em cargos e TAG do servidor.

## Última Atualização
**Data:** 01/11/2025
**Conversão para Python** - Bot convertido de Node.js para Python para facilitar deploy no Render

## Estrutura do Projeto

```
.
├── bot.py                # Arquivo principal - Bot Discord + servidor HTTP Flask
├── database.py           # Sistema de persistência em JSON
├── utils.py              # Funções auxiliares (abreviações, cálculo de fichas)
├── requirements.txt      # Dependências Python
├── cogs/                 # Comandos slash do Discord (cogs)
│   ├── ajuda.py
│   ├── inscrever.py
│   ├── verificar.py
│   ├── hashtag.py
│   ├── tag.py
│   ├── fichas.py
│   ├── tirar.py
│   ├── lista.py
│   ├── exportar.py
│   ├── atualizar.py
│   ├── estatisticas.py
│   ├── limpar.py
│   ├── remover.py
│   ├── blacklist.py
│   ├── chat.py           # Bloqueio de canal
│   └── anunciar.py
└── data/                 # Arquivos JSON de dados
    ├── config.json
    ├── participants.json
    └── blacklist.json
```

## Tecnologias

- **Python 3.11+**
- **discord.py 2.x** - Biblioteca Discord com suporte a slash commands
- **Flask** - Servidor HTTP para health check
- **aiohttp** - Cliente HTTP assíncrono
- **python-dotenv** - Gerenciamento de variáveis de ambiente

## Recursos Principais

### Sistema de Fichas
- **Ficha Base:** Todo participante recebe 1 ficha ao se inscrever
- **Fichas por Cargo:** Cargos configurados dão fichas extras
- **Fichas por TAG:** Membros com a TAG do servidor no nome ganham fichas extras

### Sistema de Abreviações

#### Abreviações de Nomes (Automático)
- Pega as duas primeiras letras de cada sobrenome
- Exemplo: "Rafael Felipe" → "Rafael FE."
- Exemplo: "Ana Maria Silva" → "Ana MA. SI."

#### Abreviações de Cargos (Automático)
O bot detecta automaticamente:
- **Server Booster** → S.B
- **Membro do Canal** → M.C
- **Moderador** → MOD
- **VIP** → VIP
- **Suporte** → SUP

Também é possível configurar abreviações personalizadas ao usar `/fichas`.

### Comando /chat
Bloqueia um canal específico para apenas o bot poder enviar mensagens. Todas as mensagens de usuários são automaticamente apagadas.

**Uso:**
- `/chat acao:on canal:#canal-sorteio` - Ativa bloqueio
- `/chat acao:off` - Desativa bloqueio
- `/chat acao:status` - Verifica status

### Listas e Exportação

#### Lista Simples
Mostra apenas os nomes completos em ordem alfabética.

#### Lista Detalhada
Mostra nomes abreviados com cargos e TAG:
```
Rafael FE.
Rafael FE. S.B
Rafael FE. M.C
Rafael FE. TAG
```

## Deploy no Render

### Configuração
1. **Environment**: Python 3
2. **Build Command**: `pip install -r requirements.txt`
3. **Start Command**: `python bot.py`
4. **Environment Variables**:
   - `DISCORD_TOKEN` (obrigatório)
   - `PORT` (opcional, padrão: 3000)

### UptimeRobot
Configure o monitoramento para o endpoint:
- URL: `https://seu-app.onrender.com/health`
- Tipo: HTTP(s)
- Intervalo: 5 minutos

O endpoint `/health` retorna status JSON do bot.

## Mudanças Recentes

### v2.0.0 - 01/11/2025 (Conversão Python)
- ✅ Bot completamente convertido de Node.js para Python
- ✅ Uso de discord.py 2.x com slash commands nativos
- ✅ Servidor Flask para health check
- ✅ Sistema de cogs para organização dos comandos
- ✅ Todas as funcionalidades mantidas da versão Node.js
- ✅ Deploy simplificado no Render com `python bot.py`

### v1.0.0 - 01/11/2025
- Criação inicial do projeto (Node.js)
- Sistema de fichas por cargo e TAG
- Comando `/chat` para bloqueio de canal
- Abreviações automáticas de nomes e cargos
- Exportação de listas em formato texto

## Notas Técnicas

### Persistência de Dados
- Todos os dados são salvos em arquivos JSON na pasta `data/`
- Sistema automático de save após cada operação
- Suporta múltiplos sorteios através do comando `/limpar`

### Servidor HTTP
- Porta padrão: 3000 (configurável via PORT)
- Endpoint `/`: Retorna status online
- Endpoint `/health`: Retorna JSON com estatísticas do bot

### Arquitetura
- **bot.py**: Ponto de entrada, carrega cogs e inicia servidor
- **cogs/**: Cada comando é um cog separado para melhor organização
- **database.py**: Singleton para acesso global aos dados
- **utils.py**: Funções puras para processamento de dados

## Comandos Disponíveis

Total: **16 comandos**
- Públicos: 3
- Administrativos: 13

Veja README.md para lista completa.
