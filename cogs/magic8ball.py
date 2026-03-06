"""
Magic 8-Ball commands for Utility-bot.
Provides random answers to user questions in the style of a Magic 8-Ball.
"""
import random
from typing import Optional
import discord
from discord.ext import commands

class Magic8Ball(commands.Cog):
    """Magic 8-Ball commands for fortune-telling and predictions."""
    
    def __init__(self, bot):
        """Initialize the Magic8Ball cog.
        
        Args:
            bot: The bot instance.
        """
        self.bot = bot
        
        # Standard Magic 8-Ball responses divided into categories
        self.positive_responses = [
            "It is certain.",
            "It is decidedly so.",
            "Without a doubt.",
            "Yes definitely.",
            "You may rely on it.",
            "As I see it, yes.",
            "Most likely.",
            "Outlook good.",
            "Yes.",
            "Signs point to yes."
        ]
        
        self.neutral_responses = [
            "Reply hazy, try again.",
            "Ask again later.",
            "Better not tell you now.",
            "Cannot predict now.",
            "Concentrate and ask again."
        ]
        
        self.negative_responses = [
            "Don't count on it.",
            "My reply is no.",
            "My sources say no.",
            "Outlook not so good.",
            "Very doubtful."
        ]
        
        # Combine all responses for random selection
        # We keep them categorized above so we can color-code the answers
        # but combine them here for easy random selection
        self.all_responses = (
            self.positive_responses +    # Affirmative answers
            self.neutral_responses +     # Uncertain answers
            self.negative_responses      # Negative answers
        )
)
    
    @commands.command(name='8ball', aliases=['magic8', 'magic8ball', 'eightball'])
    async def magic_8ball(self, ctx, *, question: Optional[str] = None):
        """Ask the Magic 8-Ball a question and receive a mystical answer.
        
        Args:
            question: The question to ask the Magic 8-Ball.
        """
        if question is None:
            await ctx.send("You need to ask a question! Try `!8ball Will I have good luck today?`")
            return
        
        # Get a random response
        response = random.choice(self.all_responses)
        
        # Create an embed for a nicer looking response
        embed = discord.Embed(
            title="🎱 Magic 8-Ball",
            color=discord.Color.purple()
        )
        
        # Determine color based on response type
        if response in self.positive_responses:
            embed.color = discord.Color.green()
        elif response in self.neutral_responses:
            embed.color = discord.Color.gold()
        else:  # negative responses
            embed.color = discord.Color.red()
        
        # Add the question and answer to the embed
        embed.add_field(
            name="Question",
            value=question,
            inline=False
        )
        
        embed.add_field(
            name="Answer",
            value=response,
            inline=False
        )
        
        await ctx.send(embed=embed)
    
    @commands.command(name='8ballstats')
    async def magic_8ball_stats(self, ctx):
        """Show statistics about the Magic 8-Ball responses."""
        total_responses = len(self.all_responses)
        positive_count = len(self.positive_responses)
        neutral_count = len(self.neutral_responses)
        negative_count = len(self.negative_responses)
        
        positive_percent = (positive_count / total_responses) * 100
        neutral_percent = (neutral_count / total_responses) * 100
        negative_percent = (negative_count / total_responses) * 100
        
        embed = discord.Embed(
            title="🎱 Magic 8-Ball Statistics",
            description="Distribution of possible answers:",
            color=discord.Color.blue()
        )
        
        embed.add_field(
            name="Positive Responses",
            value=f"{positive_count} ({positive_percent:.1f}%)",
            inline=True
        )
        
        embed.add_field(
            name="Neutral Responses",
            value=f"{neutral_count} ({neutral_percent:.1f}%)",
            inline=True
        )
        
        embed.add_field(
            name="Negative Responses",
            value=f"{negative_count} ({negative_percent:.1f}%)",
            inline=True
        )
        
        embed.set_footer(text=f"Total: {total_responses} possible responses")
        
        await ctx.send(embed=embed)

def setup(bot):
    """Add the Magic8Ball cog to the bot."""
    bot.add_cog(Magic8Ball(bot))