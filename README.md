# Discord Translator Bot
A lightweight Discord bot that automatically translates messages English <-> Korean. Designed for small servers with langauge barriers.

## Features
- Automatic translation: Detects if a message is in English or Korean and translates it to the other language.
- No command prefix needed: Type in chat, and the bot responds automatically.
- 100% free: No API keys required.
- Self-hosted: Run the bot on your own server, Raspberry Pi, or local machine.
- Privacy: Messages remain on your server and do not leave to unknown third-party servers.

## Requirements
- Python 3.10+
- Discord bot token

## Setup
1. Clone the repo: 
```shell 
git clone https://github.com/91tleg/discord-translator-bot.git
cd discord-translator-bot
```

2. Setup virtual environment
```shell
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:
```shell
pip install -r requirements.txt
```

4. Create a .env file:
```shell
touch .env
# Replace <YOUR_DISCORD_TOKEN> with your token
echo "DISCORD_TOKEN=YOUR_DISCORD_TOKEN" > .env
```

5. Invite bot to your server: 
- Go to Discord Developer Portal -> OAuth2 -> URL Generator.
- Enable Send Messages && Read Message History.
- Open the generated URL and select your server.

6. Run the bot:
```shell
python3 bot.py
```

## Usage
Type in English or Korean in any channel the bot has access to. The bot will detect the language and respond with a translation.
#### Example:
```text
User: 안녕하세요
Bot: Hello
```
```text
User: How are you?
Bot: 어떻게 지내세요?
```

## Config
- Translation engine: Currently uses GoogleTranslator from deep-translator. Change it if you don't like google.
- Languages: Supports English <-> Korean. Modify```translator_ko``` and ```translator_en``` in ```bot.py``` to change languages.
