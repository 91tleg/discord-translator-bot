import os
from dotenv import load_dotenv
import discord
from deep_translator import GoogleTranslator

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

translator_ko = GoogleTranslator(source='auto', target='ko')
translator_en = GoogleTranslator(source='auto', target='en')


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")


@client.event
async def on_message(message):
    if message.author == client.user:
        return

    text = message.content.strip()
    if not text:
        return

    contains_korean = any("가" <= ch <= "힣" for ch in text)

    try:
        if contains_korean:
            translated = translator_en.translate(text)
            await message.channel.send(f"**{translated}**")
        else:
            translated = translator_ko.translate(text)
            await message.channel.send(f"**{translated}**")

    except Exception as e:
        print("Translation error:", e)


client.run(TOKEN)
