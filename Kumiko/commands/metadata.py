from dataclasses import dataclass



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
