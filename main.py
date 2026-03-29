import discord
from discord.ext import commands
from discord import app_commands
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = "MTQ4NzU3NDU0MzE4MTU0OTc3OA.G9_f8e.Nlpgk06bHkaSbwi6FflUa-lV5TcMwrK6jkeK2o"  
GUILD_ID=int(os.getenv("GUILD_ID")) 



# Configurar intents
intents = discord.Intents.default()
intents.members = True
bot = commands.Bot(command_prefix="!", intents=intents)


# Sincronización

@bot.event
async def on_ready():
    print(f"{bot.user} está conectado ✅")
    try:
        synced = await bot.tree.sync(guild=discord.Object(id=GUILD_ID))
        print(f"Comandos sincronizados: {len(synced)}")
    except Exception as e:
        print(f"Error al sincronizar comandos: {e}")


# /instagram

@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="instagram", description="Recibe el link del Instagram oficial")
async def instagram(interaction: discord.Interaction):
    try:
        await interaction.user.send("Nuestro Instagram: https://www.instagram.com/blackmetalburzumwizard/ ")
        await interaction.response.send_message("Te envié el link por DM", ephemeral=True)
    except:
        await interaction.response.send_message("No pude enviarte DM (quizá los tienes bloqueados).", ephemeral=True)


# /youtube

# @bot.tree.command(guild=discord.Object(id=GUILD_ID), name="youtube", description="Recibe el link del canal de YouTube")
# async def youtube(interaction: discord.Interaction):
   # try:
     #   await interaction.user.send("Nuestro YouTube: https://youtube.com/tu_canal")
    #    await interaction.response.send_message("Te envié el link por DM", ephemeral=True)
   # except:
#        await interaction.response.send_message("No pude enviarte DM (los tienes bloqueados).", ephemeral=True)


# /tienda

## @bot.tree.command(guild=discord.Object(id=GUILD_ID), name="tienda", description="Recibe el link de la tienda oficial")
## async def tienda(interaction: discord.Interaction):
    ##try:
   ##     await interaction.user.send("Nuestra tienda: https://tu_tienda.com")
     ##   await interaction.response.send_message("Te envié el link por DM", ephemeral=True)
    ## except:
        await interaction.response.send_message("No pude enviarte DM (quizá los tienes bloqueados).", ephemeral=True)


# /estado

@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="estado", description="Muestra si el servidor de Discord está abierto o cerrado")
async def estado(interaction: discord.Interaction):
    try:
        response = requests.get("https://discordstatus.com/api/v2/status.json").json()
        status = response["status"]["description"]

        traducciones = {
            "All Systems Operational": "🟢 (Servidor abierto)",
            "Partial System Outage": "🟡 (Servidor inestable)",
            "Major System Outage": "🔴 (Servidor cerrado)",
            "Minor Service Outage": "🟠 (Problemas menores)"
        }

        estado_es = traducciones.get(status, "⚠ (Estado desconocido)")
        await interaction.response.send_message(estado_es)

    except Exception:
        await interaction.response.send_message("⚠ (Error al obtener el estado)")


# /link

@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="link", description="Muestra el link del servidor de Discord")
async def link(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Servidor de Discord",
        description="*IP:* `El link del servidor es:`\n📌 Link: https://discord.gg/MKBGB3pq ",
        color=discord.Color.gold()
    )
    await interaction.response.send_message(embed=embed)





@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="saludar", description="Saluda al bot")
async def saludar(interaction: discord.Interaction  ):
    # El bot responderá en el canal donde se usó el comando
    embed = discord.Embed(
        title="¡Hola!",
        description="Eres un hijueputa",
        color=discord.Color.green()
    )
    await interaction.response.send_message(embed=embed)

@bot.tree.command(guild=discord.Object(id=GUILD_ID), name="mensaje_especifico", description="Envía un mensaje a un canal específico")
async def mensaje_especifico(interaction: discord.Interaction, c: int, contenido: str):
    # Permite enviar un mensaje a cualquier canal si tienes el ID
    canal = bot.get_channel(1485677540499656795)
    if canal:
        await canal.send(contenido)
    else:
        await interaction.response.send_message("No pude encontrar ese canal.")

bot.run(TOKEN)