import discord
from discord.ext import commands
import re

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    patron = r"\bost[ií]a[s]?\b"

    if re.search(patron, message.content, re.IGNORECASE):
        await message.add_reaction("🇪🇸")

    await bot.process_commands(message)

import os
bot.run(os.getenv("DISCORD_TOKEN"))

