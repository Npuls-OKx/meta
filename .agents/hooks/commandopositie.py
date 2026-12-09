"""Herkenning van een commando op een commandopositie, gedeeld door de hooks in deze map.

Een woord telt als commando aan het begin van een deelcommando: na het begin van de regel,
na `&&`, `||`, `;`, `|`, `(`, een backtick of `$(`, en na voorvoegsels als `sudo`, `env` of
een omgevingsvariabele. Tekst die geen commando is, telt niet: de inhoud van een heredoc,
alles tussen aanhalingstekens, een teken na een backslash en shellcommentaar. Zo vangt een
hook `pip install x` en laat hij `grep "pip install"` of een notitie over `gh pr create` met
rust. Een apostrof in commentaar (`# de scenario's`) of na een backslash (`it\\'s`) opent geen
tekst.

Gebruikt door guard-install.py (#604) en kopcontrole-github.py (#602).
"""
from __future__ import annotations

import re

HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
# Waar een nieuw deelcommando begint.
SEPARATOR = re.compile(r"&&|\|\||[;|(\n`]|\$\(")
# Wat voor een commando mag staan zonder dat het het commando zelf is.
PREFIX = re.compile(r"^(?:(?:sudo|env|exec|time|nohup|command)\s+(?:-\S+\s+)*|[A-Za-z_]\w*=\S*\s+)*")
# Waar een # commentaar opent: aan het begin of na witruimte of een scheidingsteken.
VOOR_COMMENTAAR = " \t\n;&|("


def zonder_tekst(command: str) -> tuple[str, bool]:
    """Het commando met elke genoemde tekst vervangen door '', en of er een aanhalingsteken openbleef."""
    s = HEREDOC.sub(lambda m: m.group(3), command)
    uit: list[str] = []
    i, n, open_ = 0, len(s), False
    while i < n:
        c = s[i]
        if c == "\\":
            uit.append(" ")
            i += 2
        elif c == "'":
            j = s.find("'", i + 1)
            open_ = open_ or j < 0
            uit.append("''")
            i = n if j < 0 else j + 1
        elif c == '"':
            j = i + 1
            while j < n and s[j] != '"':
                j += 2 if s[j] == "\\" else 1
            open_ = open_ or j >= n
            uit.append("''")
            i = j + 1
        elif c == "#" and (i == 0 or s[i - 1] in VOOR_COMMENTAAR):
            j = s.find("\n", i)
            i = n if j < 0 else j
        else:
            uit.append(c)
            i += 1
    return "".join(uit), open_


def deelcommandos(command: str) -> list[str]:
    """De deelcommando's van een shellregel, zonder voorvoegsels en zonder genoemde tekst."""
    tekst, _ = zonder_tekst(command)
    return [PREFIX.sub("", deel.strip()) for deel in SEPARATOR.split(tekst)]


def op_commandopositie(command: str, patroon: re.Pattern[str]) -> bool:
    """Waar als een deelcommando met het patroon begint."""
    return any(patroon.match(kern) for kern in deelcommandos(command))


def onvolledig(command: str) -> bool:
    """Waar als een aanhalingsteken niet sluit: wat erna komt is dan niet betrouwbaar te lezen."""
    return zonder_tekst(command)[1]
