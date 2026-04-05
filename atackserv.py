import discord
from discord.ext import commands

# Replace 'YOUR_BOT_TOKEN' with your actual token
TOKEN = 'YOUR_BOT_TOKEN'

# Replace 'GUILD_ID' with the target guild ID
GUILD_ID = 'GUILD_ID'

# Create a bot instance
bot = commands.Bot(command_prefix='!', intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f'{bot.user} has logged in!')
    
    # Get the target guild
    guild = discord.utils.get(bot.guilds, id=int(GUILD_ID))
    if not guild:
        print("Guild not found!")
        return
    
    # Target channels to report
    target_channels = [channel for channel in guild.channels 
                      if isinstance(channel, discord.TextChannel)]
    
    # Send reports continuously
    while True:
        for channel in target_channels:
            await channel.send('Report: Server down!')
        await asyncio.sleep(60)  # Wait 60 seconds between batches

# Run the bot
bot.run(TOKEN)
