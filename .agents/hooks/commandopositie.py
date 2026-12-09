"""Herkenning van een commando op een commandopositie, gedeeld door de hooks in deze map.

Een woord telt als commando aan het begin van een deelcommando: na het begin van de regel,
na `&&`, `||`, `;`, `|`, `(`, een backtick of `$(`, en na voorvoegsels als `sudo`, `env` of
een omgevingsvariabele. Tekst die geen commando is, telt niet: de inhoud van een heredoc en
alles tussen aanhalingstekens. Zo vangt een hook `pip install x` en laat hij
`grep "pip install"` of een notitie over `gh pr create` met rust.

Gebruikt door guard-install.py (#604) en kopcontrole-github.py (#602).
"""
from __future__ import annotations

import re

# Tekst die geen commando is: de inhoud van een heredoc en alles tussen aanhalingstekens.
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
QUOTED = re.compile(r"'[^']*'|\"(?:\\.|[^\"\\])*\"")
# Waar een nieuw deelcommando begint.
SEPARATOR = re.compile(r"&&|\|\||[;|(\n`]|\$\(")
# Wat voor een commando mag staan zonder dat het het commando zelf is.
PREFIX = re.compile(r"^(?:(?:sudo|env|exec|time|nohup|command)\s+(?:-\S+\s+)*|[A-Za-z_]\w*=\S*\s+)*")


def deelcommandos(command: str) -> list[str]:
    """De deelcommando's van een shellregel, zonder voorvoegsels en zonder genoemde tekst."""
    zonder_tekst = QUOTED.sub("''", HEREDOC.sub(lambda m: m.group(3), command))
    return [PREFIX.sub("", deel.strip()) for deel in SEPARATOR.split(zonder_tekst)]


def op_commandopositie(command: str, patroon: re.Pattern[str]) -> bool:
    """Waar als een deelcommando met het patroon begint."""
    return any(patroon.match(kern) for kern in deelcommandos(command))
