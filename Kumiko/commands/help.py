import discord
from dataclasses import dataclass
from discord.ext import commands

from Kumiko.bot_config import bot, command_prefix


@dataclass
class HelpMetadata:
    cmd_name:str
    summary:str
    usage:str
    detailed_description:str|None = None
    examples:list[str]|None = None
    subcommands:dict[str, str]|None = None

    def create_help_msg(self) -> str:
        lines = [f'**{self.cmd_name}**']
        if self.detailed_description:
            lines.append(self.detailed_description)
        else:
            lines.append(self.summary)
        lines.append(f'Usage: `{self.usage}`')

        if self.examples:
            lines.append('')
            lines.append('Sample usage(s):')
            for sample in self.examples:
                lines.append(f'> `{sample}`')

        if self.subcommands:
            lines.append('')
            lines.append('**Subcommands**')
            for subcmd, docstr in self.subcommands.items():
                lines.append(f'> {subcmd} - {docstr}')

        return '\n'.join(lines)


Kumiko_commands = [
    'choose',
    'help',
    'imo',
    'lemon',
    'nusmods',
    'pekopeko',
    'poll',
    'spam',
    'suipiss',
]

@bot.command()
async def help(ctx:commands.Context, cmd:str=None) -> None:
    '''
    Usage
        help cmd

    If cmd is not provided, sends a list of all commands with a short description.
    If cmd is provided, sends a detailed description of how to use the command.
    '''
    if cmd == None:
        s  = f'Hi! My prefix is `{command_prefix}`\n'
        s += f'Use `{command_prefix}help cmd` for more detailed information on a specific command'
        emb = discord.Embed(
            title = '**Help**',
            description = s,
            color = 0xff6d01
        )

        # TODO: Make these imported from their respective command instead of stored here
        s  = f'> `{command_prefix}choose` - Choose an option from a given list of items\n'
        s += f'> `{command_prefix}help` - Used to display info about commands\n'
        s += f'> `{command_prefix}imo` - Used to send the link to a country\'s IMO page\n'
        s += f'> `{command_prefix}lemon` - Spams a lemon wave\n'
        s += f'> `{command_prefix}nusmods` - Used to look up information on modules in NUS through the NUSMods API\n'
        s += f'> `{command_prefix}pekopeko` - Generates a random string of Pekora\'s laugh\n'
        s += f'> `{command_prefix}poll` - Sends a poll in the form of a message\n'
        s += f'> `{command_prefix}spam` - Spams the chat\n'
        s += f'> `{command_prefix}suipiss` - Sends a link to a youtube video about suipiss'
        emb.add_field(
            name   = '__Commands__', 
            value  = s,
            inline = False
        )
        await ctx.channel.send(embed=emb)
        return
    
    if cmd not in Kumiko_commands:
        await ctx.send(f'I don\'t have any command called `{cmd}`')
        return
    
    await ctx.send('TODO')
