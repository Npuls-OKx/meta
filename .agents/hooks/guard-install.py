#!/usr/bin/env python3
"""Installatie-guard: agents installeren geen pakketten op de host.

Draait als PreToolUse-hook op de Bash-tool van Claude Code, gekoppeld in
.claude/settings.json. Detecteert installatie-commando's van gangbare package
managers en vraagt de mens om bevestiging. Werk in de Dev Container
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

INSTALL_PATTERNS = [
    r"\bpip3?\s+install\b",
    r"\bpython3?\s+-m\s+pip\s+install\b",
    r"\bpipx\s+install\b",
    r"\buv\s+(pip\s+install|add)\b",
    r"\bconda\s+install\b",
    r"\bpoetry\s+add\b",
    r"\beasy_install\b",
    r"\bnpm\s+(install|i|add|ci)\b",
    r"\bpnpm\s+(install|i|add)\b",
    r"\byarn\s+(add|global\s+add)\b",
]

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


def decision(command: str) -> dict | None:
    """Geef de hook-beslissing voor een commando, of None als er niets te vragen is."""
    if not any(re.search(p, command) for p in INSTALL_PATTERNS):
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
