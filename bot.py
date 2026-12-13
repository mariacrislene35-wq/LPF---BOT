import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"LPF BOT conectado: {bot.user}")

@bot.command()
async def lpf(ctx):
    await ctx.send("🏆 Bem-vindo à Liga Brasileira de Futebol!")

@bot.command()
async def regras(ctx):
    await ctx.send("📋 Consulte as regras oficiais da LPF.")

@bot.command()
async def clubes(ctx):
    await ctx.send("⚽ Central de clubes da LPF.")

bot.run(os.environ["DISCORD_TOKEN"])
