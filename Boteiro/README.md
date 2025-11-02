# Bot Discord de Sorteio (Python)

Bot Discord com sistema de fichas extras por cargos e TAG, proteção de canal, e exportação de listas.

## Recursos

- Sistema de inscrição com validação de nome e hashtag
- Fichas extras por cargos configuráveis
- Sistema de TAG que adiciona fichas extras
- Proteção de canal (apaga mensagens de não-bots)
- Exportação de listas com abreviações personalizadas
- Blacklist com motivos de banimento
- Endpoint HTTP para monitoramento no Render/UptimeRobot

## Configuração Local

1. Copie `.env.example` para `.env`
2. Configure suas credenciais do Discord:
   - `DISCORD_TOKEN`: Token do bot
   - `PORT`: Porta do servidor HTTP (padrão: 3000)

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Inicie o bot:
```bash
python bot.py
```

## Deploy no Render

Configure no Render:
- **Environment**: Python 3
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `python bot.py`
- **Environment Variables**: 
  - `DISCORD_TOKEN` (obrigatório)
  - `PORT` (opcional, padrão: 3000)

## Monitoramento com UptimeRobot

O bot inclui um servidor HTTP que responde em `/health` para monitoramento.

Configure no UptimeRobot:
- URL: `https://seu-app.onrender.com/health`
- Tipo: HTTP(s)
- Intervalo: 5 minutos

## Comandos

### Comandos Públicos
- `/inscrever` - Inscrever-se no sorteio
- `/verificar` - Verificar status de inscrição
- `/ajuda` - Listar comandos disponíveis

### Comandos Administrativos
- `/hashtag` - Definir hashtag oficial do sorteio
- `/tag` - Configurar verificação de tag do servidor
- `/fichas` - Adicionar fichas extras para cargos (com abreviações)
- `/tirar` - Remover fichas extras de cargos
- `/lista` - Listar participantes (com/sem abreviações)
- `/exportar` - Exportar lista de participantes
- `/atualizar` - Atualizar fichas dos participantes
- `/estatisticas` - Ver estatísticas do sorteio
- `/limpar` - Limpar inscrições e mensagens
- `/remover` - Remover um participante
- `/blacklist` - Gerenciar lista de bloqueios
- `/chat` - Bloquear chat em um canal (ON/OFF)
- `/anunciar` - Enviar anúncio no canal

## Sistema de Abreviações

### Abreviações de Nomes (Automático)
- Pega as 2 primeiras letras de cada sobrenome
- Exemplo: "Rafael Felipe" → "Rafael FE."

### Abreviações de Cargos (Automático)
O bot detecta automaticamente:
- Server Booster → S.B
- Membro do Canal → M.C
- Moderador → MOD
- VIP → VIP
- Suporte → SUP

## Listas

### Lista Simples
```
Ana Silva
Rafael Felipe
```

### Lista Detalhada
```
Rafael FE.
Rafael FE. S.B
Rafael FE. M.C
Rafael FE. TAG
```
