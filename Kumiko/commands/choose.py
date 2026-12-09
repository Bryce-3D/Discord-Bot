import random
from discord.ext import commands

from Kumiko.bot_config import bot, command_prefix
from Kumiko.commands.metadata import HelpMetadata



HELP_DOC = HelpMetadata(
    cmd_name='choose',
    summary='Choose an option from a given list of items',
    usage=f'{command_prefix}choose options...',
    examples=[
        f'{command_prefix}choose 1 2 3',
        f'{command_prefix}choose Maimai Chunithm "Sound Voltex"',
    ],
)

@bot.command()
async def choose(ctx:commands.Context, *items:str) -> None:
    '''Prints a random item from a list of items'''
    if len(items) == 0:
        await ctx.send('Please put at least one option')
        return
    await ctx.send(random.choice(items))
