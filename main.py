import discord
import random
from discord.ext import commands
from config import token
from logic import Pokemon, Wizard, Fighter

intents = discord.Intents.default()  # Getting the default settings
intents.messages = True              # Allowing the bot to process messages
intents.message_content = True       # Allowing the bot to read message content
intents.guilds = True                # Allowing the bot to work with servers (guilds)

bot = commands.Bot(command_prefix='!', intents=intents)

# An event that is triggered when the bot is ready to run
@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')  # Outputs the bot's name to the console

@bot.command()
async def yo(ctx):
    await ctx.send('yo what is up')
# to create a pokemon
@bot.command()
async def go(ctx):
    author = ctx.author.name  # Dapatkan nama pengguna yang menggunakan perintah
    if author not in Pokemon.pokemons:  # Periksa apakah pengguna ini memiliki Pokemon 
        chance = random.randint(1, 3)  # Menghasilkan angka acak dari 1 hingga 3
        # Buat objek Pokemon tergantung pada nomor acak
        if chance == 1:
            pokemon = Pokemon(author)  # Membuat Pokemon standar
        elif chance == 2:
            pokemon = Wizard(author)  # Membuat Pokemon Wizard 
        elif chance == 3:
            pokemon = Fighter(author)  # Membuat Pokemon Fighter 
        await ctx.send(await pokemon.info())  # Mengirim informasi tentang Pokemon 
        image_url = await pokemon.show_img()  # Mendapatkan URL gambar Pokemon
        if image_url:
            embed = discord.Embed()  # Membuat pesan yang disematkan (embed)
            embed.set_image(url=image_url)  # Menyematkan gambar ke dalam pesan
            await ctx.send(embed=embed)  # Mengirim sematan dengan gambar
        else:
            await ctx.send("Gagal menampilkan gambar Pokemon.")  # Melaporkan kesalahan jika kami tidak dapat memuat gambar Pokemon 
    else:
        await ctx.send("Kamu berhasil mendapatkan Pokemon!")  # Menginformasikan kepada pengguna bahwa Pokemon telah dibuat

# to attack pokemon
@bot.command()
async def attack(ctx):
    target = ctx.message.mentions[0] if ctx.message.mentions else None  # Mendapatkan pengguna yang disebutkan dalam pesan
    if target:  # Memeriksa apakah ada pengguna yang disebutkan
        # Memeriksa apakah yang diserang dan yang bertahan memiliki Pokemon 
        if target.name in Pokemon.pokemons and ctx.author.name in Pokemon.pokemons:
            enemy = Pokemon.pokemons[target.name]  # Mendapatkan Pokemon pemain bertahan
            attacker = Pokemon.pokemons[ctx.author.name]  # Mendapatkan Pokemon penyerang 
            result = await attacker.attack(enemy)  # Melakukan serangan dan mendapatkan hasilnya
            await ctx.send(result)  # Mengirimkan hasil serangan ke saluran
        elif target.name == ctx.author.name:
            await ctx.send("malah nyerang sendiri?!?!")  # Menginformasikan kepada pengguna bahwa mereka tidak bisa menyerang diri mereka sendiri
        else:
            await ctx.send("Kedua player harus memiliki Pokemon untuk memulai pertempuran!")  # Mengumumkan bahwa setidaknya salah satu petarung tidak memiliki Pokemon 
    else:
        await ctx.send("Tentukan pengguna yang ingin Kalian serang dengan menyebut mereka.")  # Meminta untuk menyebutkan pengguna untuk menyerang

@bot.command()
async def info(ctx):
    if ctx.author.name in Pokemon.pokemons:
        pok = Pokemon.pokemons[ctx.author.name]
        info = await pok.info()  # Mendapatkan informasi tentang Pokemon pengguna
        image_url = await pok.show_img()  # Mendapatkan URL gambar Pokemon pengguna
        if image_url:
            embed = discord.Embed()  # Membuat pesan yang disematkan (embed)
            embed.set_image(url=image_url)  # Menyematkan gambar ke dalam pesan
            await ctx.send(embed=embed)  # Mengirim sematan dengan gambar
        await ctx.send(info, f"({ctx.author.name})")  # Mengirimkan informasi ke saluran
    else:
        await ctx.send("Kamu belum memiliki Pokemon. Gunakan perintah !go untuk mendapatkan satu.")  # Memberitahu pengguna bahwa mereka belum memiliki Pokemon

@bot.command()
async def feed(ctx):
    author = ctx.author.name # auuthor menjadi penggunanya
    if author in Pokemon.pokemons: # periksa apakah pengguuna ada pokemon
        pokemon = Pokemon.pokemons[author]
        response = await pokemon.feed()
        await ctx.send(response)
    else:
        await ctx.send("You don't have pokemon, use command '!go' first") # memberitahu pengguna bahwa pengguna tidak ada pokemon

@bot.command()
async def cmds(ctx):
    commands_list = [
        "!go - Untuk mendapatkan Pokemon",
        "!attack @username - Untuk menyerang pemain lain",
        "!cmds - Untuk menampilkan daftar perintah",
        "!info - Untuk menampilkan informasi Pokemon Anda",
        "!feed - Untuk mengasih makanan kepada Pokemonmu"
    ]
    await ctx.send("Daftar Perintah:\n" + "\n".join(commands_list))  # Mengirimkan daftar perintah ke saluran

bot.run(token) # Running the bot