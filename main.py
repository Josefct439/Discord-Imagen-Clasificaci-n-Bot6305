import discord
from discord.ext import commands
from model import get_class

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def clasificar(ctx):
    if ctx.message.attachments:
        for archivo in ctx.message.attachments:
            nombre = archivo.filename
            url = archivo.url
            await archivo.save(nombre)
            await ctx.send(f"Archivo guardado en {nombre}")
            
            #try -except
            try: 
                class_name = get_class("keras_model.h5", "labels.txt", nombre)
                if class_name == "Tres leches":
                    await ctx.send("Esto es un gato real -......")
                elif class_name == "IA":
                    await ctx.send("Este es un gato generado por IA .....")
                elif class_name == "IA":
                    await ctx.send("Este es un gato generado por IA .....")
            except:
                await ctx.send("Ha ocurrido un error, no se pudo clasificar, envia una imagen en el formato correcto: PNG, JPG o JPEG")
            
    else:
        await ctx.send("No hay archivos adjuntos en el mensaje")

bot.run("token")