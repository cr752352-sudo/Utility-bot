#!/usr/bin/env python3
"""
Utility-bot: A Discord bot with various utility commands.
"""
import logging
from typing import Optional, List
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Import utility functions
from utils import get_env, ensure_directory

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('utility-bot')

# Load environment variables
load_dotenv()
TOKEN = get_env('DISCORD_TOKEN')
DEFAULT_PREFIX = get_env('COMMAND_PREFIX', '!')

# Ensure config directory exists
ensure_directory('config')

# Bot configuration
# Discord.py requires intents to be specified for certain features
# See: https://discordpy.readthedocs.io/en/latest/intents.html
intents = discord.Intents.default()
intents.message_content = True  # Required to read message content for commands

# Initialize bot with command prefix
# This will allow users to trigger commands with the prefix (e.g. !help)
bot = commands.Bot(
    command_prefix=DEFAULT_PREFIX,  # Set from environment or default to !
    intents=intents,  # Pass the configured intents
    description="A utility Discord bot with various helpful commands"
)

@bot.event
async def on_ready():
    """Event triggered when the bot is ready and connected to Discord."""
    logger.info(f'{bot.user.name} has connected to Discord!')
    logger.info(f'Connected to {len(bot.guilds)} guilds')
    
    # Set bot status
    await bot.change_presence(activity=discord.Activity(
        type=discord.ActivityType.listening, 
        name=f"{DEFAULT_PREFIX}help"
    ))

@bot.event
async def on_command_error(ctx, error):
    """Handle command errors."""
    if isinstance(error, commands.CommandNotFound):
        await ctx.send(f"Command not found. Use `{DEFAULT_PREFIX}help` to see available commands.")
    elif isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Missing required argument. Use `{DEFAULT_PREFIX}help {ctx.command}` for more information.")
    else:
        logger.error(f"An error occurred: {error}")
        await ctx.send(f"An error occurred: {error}")

# Basic utility commands
@bot.command(name='ping', help='Check bot latency')
async def ping(ctx):
    """Check bot latency."""
    latency = round(bot.latency * 1000)
    await ctx.send(f'Pong! Latency: {latency}ms')

@bot.command(name='echo', help='Repeats what you say')
async def echo(ctx, *, message: str):
    """Echo back the user's message."""
    await ctx.send(message)

# Load cogs (extensions)
initial_extensions = [
    'cogs.setup',
    'cogs.magic8ball',
]

for extension in initial_extensions:
    try:
        bot.load_extension(extension)
    except Exception as e:
        logger.error(f'Failed to load extension {extension}: {e}')

if __name__ == '__main__':
    if TOKEN is None:
        logger.error("No Discord token found. Please set the DISCORD_TOKEN environment variable.")
    else:
        bot.run(TOKEN)