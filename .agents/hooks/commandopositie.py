"""Herkenning van een commando op een commandopositie, gedeeld door de hooks in deze map.

Een woord telt als commando aan het begin van een deelcommando: na het begin van de regel,
na `&&`, `||`, `;`, `|`, `(`, een backtick of `$(`, en na voorvoegsels als `sudo`, `env` of
een omgevingsvariabele. Tekst die geen commando is, telt niet: de inhoud van een heredoc,
alles tussen aanhalingstekens, een teken na een backslash en shellcommentaar. Zo vangt een
hook `pip install x` en laat hij `grep "pip install"` of een notitie over `gh pr create` met
rust. Een apostrof in commentaar (`# de scenario's`) of na een backslash (`it\\'s`) opent geen
tekst.

Daarnaast levert `tokens_per_deelcommando` per deelcommando de woorden na shell-ontleding, met
voorvoegsels als `VAR=waarde` erbij en zonder heredoc-inhoud en omleidingen. Een woord draagt in
`dynamisch` of de shell er nog iets in invult (`$` of een backtick buiten enkele aanhalingstekens).
Een commandosubstitutie (`$(...)` of een backtick) blijft deel van haar woord en levert daarnaast
haar eigen deelcommando's, want de shell voert haar uit.

Gebruikt door guard-install.py (#604), kopcontrole-github.py (#602), githubtekst.py en
aftekening-poort.py (#613).
"""
from __future__ import annotations

import re

HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
HEREDOC_INHOUD = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n(.*?)\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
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


# Een toewijzing vooraan een deelcommando: NAAM=waarde.
TOEWIJZING = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
# Woorden van de shell die voor het commando staan zonder het commando te zijn.
SLEUTELWOORDEN = {"!", "{", "if", "then", "else", "elif", "while", "until", "do", "time"}
# Commando's die een ander commando starten; per commando de opties die een waarde meenemen.
OMHULSELS = {
    "sudo": {"-u", "-g", "-C", "-D", "-h", "-p", "-r", "-t", "-U"},
    "env": {"-u", "-C", "-S", "--unset", "--chdir"},
    "exec": {"-a"},
    "nohup": set(),
    "command": set(),
    "builtin": set(),
    "nice": {"-n", "--adjustment"},
    "timeout": {"-s", "-k", "--signal", "--kill-after"},
    "xargs": {"-I", "-L", "-n", "-P", "-s", "-d", "-E", "-a"},
    "stdbuf": {"-i", "-o", "-e"},
    "ionice": {"-c", "-n", "-p"},
}


class Woord(str):
    """Een woord na shell-ontleding; `dynamisch` is waar als de shell er nog iets in invult."""
    dynamisch: bool = False


def dynamisch(woord: str) -> bool:
    """Of de shell in dit woord nog iets invult; voor een gewone str: of er `$` of een backtick in staat."""
    if isinstance(woord, Woord):
        return woord.dynamisch
    return "$" in woord or "`" in woord


def basisnaam(woord: str) -> str:
    """Het laatste deel van een pad: /usr/bin/git wordt git."""
    return woord.rstrip("/").rsplit("/", 1)[-1]


def _sluit_haakje(s: str, i: int) -> int:
    """De positie van het haakje dat `(` op positie i - 1 sluit, of len(s) als het niet sluit."""
    diepte, n = 1, len(s)
    while i < n:
        c = s[i]
        if c == "\\":
            i += 2
            continue
        if c == "'":
            j = s.find("'", i + 1)
            i = n if j < 0 else j + 1
            continue
        if c == '"':
            j = i + 1
            while j < n and s[j] != '"':
                j += 2 if s[j] == "\\" else 1
            i = j + 1
            continue
        if c == "(":
            diepte += 1
        elif c == ")":
            diepte -= 1
            if diepte == 0:
                return i
        i += 1
    return n


def _sluit_backtick(s: str, i: int) -> int:
    """De positie van de backtick die de backtick op positie i - 1 sluit, of len(s)."""
    n = len(s)
    while i < n and s[i] != "`":
        i += 2 if s[i] == "\\" else 1
    return min(i, n)


def tokens_per_deelcommando(command: str) -> list[list[str]]:
    """Per deelcommando de woorden na shell-ontleding, in de volgorde waarin de shell ze uitvoert.

    Scheidingstekens zijn `&&`, `||`, `;`, `|`, `&`, haakjes en een nieuwe regel. Aanhalingstekens
    en backslashes zijn verwerkt, shellcommentaar en heredoc-inhoud zijn weg, een omleiding valt
    met haar doel weg. Elk woord is een `Woord` (een str) met `dynamisch` erbij.
    """
    s = HEREDOC.sub(lambda m: m.group(3), command)
    delen: list[list[str]] = []
    huidig: list[str] = []
    tekens: list[str] | None = None
    dyn = False
    doel_weg = False
    i, n = 0, len(s)

    def sluit_woord() -> None:
        nonlocal tekens, dyn, doel_weg
        if tekens is None:
            return
        if doel_weg:
            doel_weg = False
        else:
            woord = Woord("".join(tekens))
            woord.dynamisch = dyn
            huidig.append(woord)
        tekens, dyn = None, False

    def sluit_deel() -> None:
        nonlocal huidig, doel_weg
        sluit_woord()
        doel_weg = False
        if huidig:
            delen.append(huidig)
        huidig = []

    def voeg(tekst: str) -> None:
        nonlocal tekens
        if tekens is None:
            tekens = []
        tekens.append(tekst)

    def substitutie(begin: int, eind: int, binnen: str) -> None:
        """Een commandosubstitutie: haar tekst blijft in het woord, haar deelcommando's gaan voor."""
        nonlocal dyn
        voeg(s[begin:eind])
        dyn = True
        delen.extend(tokens_per_deelcommando(binnen))

    while i < n:
        c = s[i]
        if c == "\\":
            if i + 1 < n and s[i + 1] == "\n":
                i += 2
                continue
            voeg(s[i + 1] if i + 1 < n else "")
            i += 2
        elif c == "'":
            j = s.find("'", i + 1)
            j = n if j < 0 else j
            voeg(s[i + 1:j])
            i = j + 1
        elif c == '"':
            voeg("")
            j = i + 1
            while j < n and s[j] != '"':
                if s[j] == "\\" and j + 1 < n:
                    volgend = s[j + 1]
                    voeg(volgend if volgend in '$`"\\' else ("" if volgend == "\n" else "\\" + volgend))
                    j += 2
                elif s.startswith("$(", j):
                    eind = _sluit_haakje(s, j + 2)
                    substitutie(j, eind + 1, s[j + 2:eind])
                    j = eind + 1
                elif s[j] == "`":
                    eind = _sluit_backtick(s, j + 1)
                    substitutie(j, eind + 1, s[j + 1:eind])
                    j = eind + 1
                else:
                    if s[j] == "$" and j + 1 < n and s[j + 1] not in ' \t\n"':
                        dyn = True
                    voeg(s[j])
                    j += 1
            i = j + 1
        elif s.startswith("$(", i):
            eind = _sluit_haakje(s, i + 2)
            substitutie(i, eind + 1, s[i + 2:eind])
            i = eind + 1
        elif c == "`":
            eind = _sluit_backtick(s, i + 1)
            substitutie(i, eind + 1, s[i + 1:eind])
            i = eind + 1
        elif c in " \t":
            sluit_woord()
            i += 1
        elif c == "#" and tekens is None:
            j = s.find("\n", i)
            i = n if j < 0 else j
        elif s.startswith("&>", i) or c in "<>":
            # Een omleiding: een bestandsnummer ervoor en het doel erna horen niet bij de woorden.
            if tekens is not None and "".join(tekens).isdigit() and not dyn:
                tekens = None
            sluit_woord()
            j = i + (2 if c == "&" else 1)
            while j < n and s[j] in "<>&|":
                j += 1
            i = j
            doel_weg = True
        elif s.startswith(("&&", "||", ";;", "|&"), i):
            sluit_deel()
            i += 2
        elif c in ";|&()\n":
            sluit_deel()
            i += 1
        else:
            if c == "$" and i + 1 < n and s[i + 1] not in " \t\n":
                dyn = True
            voeg(c)
            i += 1
    sluit_deel()
    return delen


def commandowoord(woorden: list[str]) -> int | None:
    """De positie van het commando in een deelcommando, na toewijzingen, sleutelwoorden en omhulsels."""
    i, n = 0, len(woorden)
    while i < n:
        woord = woorden[i]
        naam = basisnaam(woord)
        if TOEWIJZING.match(woord) or woord in SLEUTELWOORDEN:
            i += 1
        elif naam in OMHULSELS:
            met_waarde = OMHULSELS[naam]
            i += 1
            while i < n and woorden[i].startswith("-") and woorden[i] != "-":
                i += 2 if woorden[i] in met_waarde else 1
            if naam == "timeout" and i < n:
                i += 1  # de duur
        else:
            return i
    return None


def heredocs(command: str) -> list[tuple[str, str]]:
    """Per heredoc de regel waarop hij opent (zonder de heredoc-aanduiding) en zijn inhoud."""
    uit: list[tuple[str, str]] = []
    for m in HEREDOC_INHOUD.finditer(command):
        begin = command.rfind("\n", 0, m.start()) + 1
        uit.append((command[begin:m.start()] + m.group(3), m.group(4)))
    return uit
