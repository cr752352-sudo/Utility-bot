"""
Setup commands for Utility-bot.
Allows server administrators to configure the bot's settings.
"""
import json
import os
import logging
from typing import Optional, Dict, Any
import discord
from discord.ext import commands

# Import utility functions
from utils import ensure_directory

# Set up logging
logger = logging.getLogger('utility-bot')

class Setup(commands.Cog):
    """Commands for setting up and configuring the bot."""
    
    def __init__(self, bot):
        """Initialize the Setup cog.
        
        Args:
            bot: The bot instance.
        """
        self.bot = bot
        self.config_dir = 'config'
        self.ensure_config_dir()
        
    def ensure_config_dir(self):
        """Create the config directory if it doesn't exist."""
        ensure_directory(self.config_dir)
    
    def get_guild_config_path(self, guild_id: int) -> str:
        """Get the path to a guild's configuration file.
        
        Args:
            guild_id: The Discord guild ID.
            
        Returns:
            str: The path to the guild's config file.
        """
        return os.path.join(self.config_dir, f"{guild_id}.json")
    
    def load_guild_config(self, guild_id: int) -> Dict[str, Any]:
        """Load a guild's configuration from file.
        
        Args:
            guild_id: The Discord guild ID.
            
        Returns:
            dict: The guild configuration.
        """
        config_path = self.get_guild_config_path(guild_id)
        if os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                logger.error(f"Failed to parse config file for guild {guild_id}")
                return {}
        return {}
    
    def save_guild_config(self, guild_id: int, config: Dict[str, Any]):
        """Save a guild's configuration to file.
        
        Args:
            guild_id: The Discord guild ID.
            config: The guild configuration to save.
        """
        config_path = self.get_guild_config_path(guild_id)
        try:
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=2)
            logger.info(f"Saved config for guild {guild_id}")
        except Exception as e:
            logger.error(f"Failed to save config for guild {guild_id}: {e}")
    
    @commands.group(name='setup', invoke_without_command=True)
    @commands.has_permissions(administrator=True)
    async def setup(self, ctx):
        """Configure the bot for this server.
        
        This command allows server administrators to configure various
        settings for the bot. Use subcommands to configure specific settings.
        """
        if ctx.invoked_subcommand is None:
            embed = discord.Embed(
                title="Bot Setup",
                description="Configure the bot for your server.",
                color=discord.Color.blue()
            )
            
            prefix = self.bot.command_prefix
            if callable(prefix):
                prefix = prefix(self.bot, ctx.message)
            if isinstance(prefix, list):
                prefix = prefix[0]
                
            embed.add_field(
                name="Available Commands",
                value=(
                    f"`{prefix}setup prefix <prefix>` - Change the command prefix\n"
                    f"`{prefix}setup welcome <#channel>` - Set the welcome channel\n"
                    f"`{prefix}setup show` - Show current configuration\n"
                ),
                inline=False
            )
            
            await ctx.send(embed=embed)
    
    @setup.command(name='prefix')
    async def set_prefix(self, ctx, prefix: str):
        """Set the command prefix for this server.
        
        Args:
            prefix: The new command prefix.
        """
        if len(prefix) > 5:
            await ctx.send("Prefix must be 5 characters or less.")
            return
            
        config = self.load_guild_config(ctx.guild.id)
        config['prefix'] = prefix
        self.save_guild_config(ctx.guild.id, config)
        
        await ctx.send(f"Command prefix set to `{prefix}`")
    
    @setup.command(name='welcome')
    async def set_welcome(self, ctx, channel: discord.TextChannel):
        """Set the welcome channel for this server.
        
        Args:
            channel: The channel to send welcome messages to.
        """
        config = self.load_guild_config(ctx.guild.id)
        config['welcome_channel'] = channel.id
        self.save_guild_config(ctx.guild.id, config)
        
        await ctx.send(f"Welcome channel set to {channel.mention}")
    
    @setup.command(name='show')
    async def show_config(self, ctx):
        """Show the current configuration for this server."""
        config = self.load_guild_config(ctx.guild.id)
        
        if not config:
            await ctx.send("No configuration set for this server.")
            return
            
        embed = discord.Embed(
            title=f"Configuration for {ctx.guild.name}",
            color=discord.Color.blue()
        )
        
        if 'prefix' in config:
            embed.add_field(
                name="Command Prefix",
                value=f"`{config['prefix']}`",
                inline=False
            )
            
        if 'welcome_channel' in config:
            channel_id = config['welcome_channel']
            channel = ctx.guild.get_channel(channel_id)
            channel_mention = channel.mention if channel else f"Unknown (ID: {channel_id})"
            embed.add_field(
                name="Welcome Channel",
                value=channel_mention,
                inline=False
            )
            
        await ctx.send(embed=embed)

def setup(bot):
    """Add the Setup cog to the bot."""
    bot.add_cog(Setup(bot))