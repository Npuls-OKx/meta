#!/usr/bin/env python3
"""Installatie-guard: agents installeren geen pakketten op de host.

Draait als PreToolUse-hook op de Bash-tool van Claude Code, gekoppeld in
.claude/settings.json. Detecteert installatie-commando's van gangbare package
managers op een commandopositie en vraagt de mens om bevestiging. Een
installatiecommando dat als tekst in een argument of heredoc staat, telt niet. Werk in de Dev Container
(.devcontainer/) en voeg dependencies daar toe.

Stdin: JSON met o.a. {"tool_name": "Bash", "tool_input": {"command": "..."}}.
Stdout bij een installatie: {"hookSpecificOutput": {"hookEventName": "PreToolUse",
"permissionDecision": "ask", "permissionDecisionReason": "..."}}.
Geen installatie, of onleesbare invoer: geen uitvoer, en de gewone toestemming geldt.
Een andere tool sluit aan door hetzelfde script aan te roepen met dit formaat.

Bron: https://code.claude.com/docs/en/hooks (PreToolUse decision control).
Wil je een harde blokkade in plaats van een bevestigingsvraag, zet dan "deny".
"""
from __future__ import annotations

import sys
import json
import re

# Een installatie telt alleen op een commandopositie: aan het begin van een deelcommando,
# eventueel na sudo, env of een omgevingsvariabele, en met een pad ervoor (.venv/bin/pip).
INSTALL_PATTERNS = [
    r"pip3?\s+install\b",
    r"python3?\s+-m\s+pip\s+install\b",
    r"pipx\s+install\b",
    r"uv\s+(pip\s+install|add)\b",
    r"conda\s+install\b",
    r"poetry\s+add\b",
    r"easy_install\b",
    r"npm\s+(install|i|add|ci)\b",
    r"pnpm\s+(install|i|add)\b",
    r"yarn\s+(add|global\s+add)\b",
]
INSTALL = re.compile(r"(?:\S*/)?(?:" + "|".join(INSTALL_PATTERNS) + ")")

# Tekst die geen commando is: de inhoud van een heredoc en alles tussen aanhalingstekens.
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n.*?\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
QUOTED = re.compile(r"'[^']*'|\"(?:\\.|[^\"\\])*\"")
# Waar een nieuw deelcommando begint.
SEPARATOR = re.compile(r"&&|\|\||[;|(\n`]|\$\(")
# Wat voor een commando mag staan zonder dat het het commando zelf is.
PREFIX = re.compile(r"^(?:(?:sudo|env|exec|time|nohup|command)\s+(?:-\S+\s+)*|[A-Za-z_]\w*=\S*\s+)*")

AGENT_MSG = (
    "Projecthook: installeer geen pakketten op de host. "
    "Werk in de Dev Container (.devcontainer/, 'Reopen in Container'). "
    "Nieuwe dependency nodig? Voeg die toe aan .devcontainer/requirements.txt "
    "(Python), .devcontainer/Dockerfile (systeem/CLI) of postCreateCommand in "
    ".devcontainer/devcontainer.json (Node) en rebuild de container."
)
USER_MSG = (
    "Pakket-installatie gedetecteerd. Alleen toestaan als dit IN de Dev Container "
    "draait; draait dit op je host, weiger het dan."
)


def command_from(raw: str) -> str:
    """Haal het shellcommando uit de hook-invoer; leeg bij onleesbare invoer."""
    try:
        data = json.loads(raw) if raw.strip() else {}
    except ValueError:
        return ""
    tool_input = data.get("tool_input") if isinstance(data, dict) else None
    if not isinstance(tool_input, dict):
        return ""
    return str(tool_input.get("command") or "")


def installs(command: str) -> bool:
    """Waar als een deelcommando een installatie is; genoemde tekst telt niet."""
    zonder_tekst = QUOTED.sub("''", HEREDOC.sub(lambda m: m.group(3), command))
    for deel in SEPARATOR.split(zonder_tekst):
        kern = PREFIX.sub("", deel.strip())
        if INSTALL.match(kern):
            return True
    return False


def decision(command: str) -> dict | None:
    """Geef de hook-beslissing voor een commando, of None als er niets te vragen is."""
    if not installs(command):
        return None
    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "ask",
            "permissionDecisionReason": USER_MSG + " " + AGENT_MSG,
        }
    }


def main() -> None:
    result = decision(command_from(sys.stdin.read()))
    if result is not None:
        print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
