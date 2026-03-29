import random
import discord
from discord.ext import commands
from discord import app_commands
import os
from dotenv import load_dotenv
from main import GUILD_ID

load_dotenv()
TOKEN = os.getenv("MTQ4NzU3NDU0MzE4MTU0OTc3OA.G9_f8e.Nlpgk06bHkaSbwi6FflUa-lV5TcMwrK6jkeK2o")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


# 🏓 Ping


    
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="ping", description="Responde pong")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("🏓 Pong!")

# 🎱 8ball
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="8ball", description="Haz una pregunta")
@app_commands.describe(pregunta="Tu pregunta")
async def eightball(interaction: discord.Interaction, pregunta: str):
    respuestas = ["Sí", "No", "Tal vez", "Obvio", "Ni idea"]
    await interaction.response.send_message(f"🎱 {random.choice(respuestas)}")

# 🎲 Dado
@bot.tree.command(guild=discord.Object(id=GUILD_ID),name="dado", description="Lanza un dado")
async def dado(interaction: discord.Interaction):
    await interaction.response.send_message(f"🎲 Salió: {random.randint(1,6)}")

# 🪙 Cara o sello
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="coinflip", description="Cara o sello")
async def coinflip(interaction: discord.Interaction):
    resultado = "Cara" if random.random() > 0.5 else "Sello"
    await interaction.response.send_message(f"🪙 {resultado}")

# 🖼️ Avatar
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="avatar", description="Ver avatar")
@app_commands.describe(usuario="Usuario")
async def avatar(interaction: discord.Interaction, usuario: discord.User = None):
    user = usuario or interaction.user
    await interaction.response.send_message(user.display_avatar.url)

# 👤 User info
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="userinfo", description="Info de usuario")
@app_commands.describe(usuario="Usuario")
async def userinfo(interaction: discord.Interaction, usuario: discord.User = None):
    user = usuario or interaction.user
    await interaction.response.send_message(f"👤 Nombre: {user.name}\n🆔 ID: {user.id}")

# 🏠 Server info
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="serverinfo", description="Info del servidor")
async def serverinfo(interaction: discord.Interaction):
    guild = interaction.guild
    await interaction.response.send_message(
        f"🏠 Servidor: {guild.name}\n👥 Miembros: {guild.member_count}"
    )

# 📢 Say
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="say", description="El bot repite")
@app_commands.describe(mensaje="Mensaje")
async def say(interaction: discord.Interaction, mensaje: str):
    await interaction.response.send_message(mensaje)

# 🤗 Hug
@bot.tree.command(guild=discord.Object(id=GUILD_ID),name="hug", description="Abrazar")
@app_commands.describe(usuario="Usuario")
async def hug(interaction: discord.Interaction, usuario: discord.User):
    await interaction.response.send_message(f"🤗 {interaction.user.mention} abrazó a {usuario.mention}")

# 👋 Slap
@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="slap", description="Bofetada")
@app_commands.describe(usuario="Usuario")
async def slap(interaction: discord.Interaction, usuario: discord.User):
    await interaction.response.send_message(f"👋 {interaction.user.mention} abofeteó a {usuario.mention}")