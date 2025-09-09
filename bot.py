import discord
from discord.ext import commands
from dotenv import load_dotenv
import os

# 🔹 load file .env
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
LOG_CHANNEL_ID = int(os.getenv("LOG_CHANNEL_ID", "0"))

intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.voice_states = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Bot {bot.user} sudah online!")

@bot.event
async def on_voice_state_update(member, before, after):
    channel = bot.get_channel(LOG_CHANNEL_ID)
    if channel is None:
        return

    if before.channel is None and after.channel is not None:
        await channel.send(f"🔊 **{member.display_name}** joined **{after.channel.name}**")
    elif before.channel is not None and after.channel is None:
        await channel.send(f"🔇 **{member.display_name}** left **{before.channel.name}**")
    elif before.channel != after.channel:
        await channel.send(
            f"➡️ **{member.display_name}** moved from **{before.channel.name}** to **{after.channel.name}**"
        )

bot.run(TOKEN)
