import discord
from discord import app_commands
from discord.ext import commands

# Replace this with your bot token
TOKEN = ""

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user} (ID: {bot.user.id})")
    try:
        synced = await bot.tree.sync()
        print(f"🔁 Synced {len(synced)} slash commands")
    except Exception as e:
        print(f"❌ Error syncing commands: {e}")

# This creates a slash command (/ping)
@bot.tree.command(name="ping", description="Check if the bot is alive!")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong! 🏓")

bot.run(TOKEN)
