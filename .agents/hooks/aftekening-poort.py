#!/usr/bin/env python3
"""Aftekening-poort: een agent slaat de aftekening niet over (issue #613, AC-4).

De agent kiest zelf hoe hij werkt; de poort zelf blijft dicht. Deze hook weigert de omwegen:
- git-hooks overslaan: `--no-verify` (en elke afkorting vanaf `--no-v`) bij `git push` en
  `git commit`, en `-n` bij `git commit`, ook in een cluster als `-anm`;
- `core.hooksPath` wijzigen: via `git config`, `git -c`, `git --config-env` of een
  `GIT_CONFIG_*`-variabele. Het herstel `git config core.hooksPath .agents/githooks` gaat door;
- zelf een commit-status of check run zetten: `gh api` met een schrijvende methode op een pad
  met `statuses` of `check-runs`, een GraphQL-mutatie op een check run, of een GitHub-tool via MCP
  met `status` of `check_run` in de naam en een ander werkwoord dan get, list of read;
- `aftekenen.py --poortwijziging`: die route is voor een teamlid in zijn eigen terminal;
- zelf een regel `Tegenlezing eisen, ...` of `Testgevallen goedgekeurd: ...` plaatsen: die
  regels zet `tools/scripts/testgevallen.py`.
Een commando binnen `bash -c`, `sh -c`, `eval` of een heredoc naar een shell wordt ook beoordeeld.

Twee ingangen, beide tool-onafhankelijk:
  python3 .agents/hooks/aftekening-poort.py --commando "<shellcommando>" [--cwd <map>]
  python3 .agents/hooks/aftekening-poort.py < hook-invoer.json

De hook-invoer is het PreToolUse-formaat van Claude Code, gekoppeld in .claude/settings.json.
Code 0 laat door, code 2 weigert met de reden op stderr. Onleesbare invoer en een onverwachte fout
in de hook laten door: de hook mag het werk niet stilleggen. Een uitzondering: een commando dat te
diep genest is (een `RecursionError`, of `$(` dieper dan MAX_SUBSTITUTIE) wordt geweigerd, want
juist daar kan een omweg in zitten die de hook niet meer ziet. De poort zelf staat in
tools/scripts/aftekenen.py; deze hook houdt alleen de omwegen dicht.

De ontleding komt uit commandopositie.py en githubtekst.py, gedeeld met de andere hooks.
Bron hookformaat: https://code.claude.com/docs/en/hooks (PreToolUse, exitcode 2 blokkeert).
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

HIER = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HIER))
try:
    from commandopositie import (
        TOEWIJZING, basisnaam, commandowoord, dynamisch, heredocs, tokens_per_deelcommando,
    )
    from githubtekst import (
        GH_RUW, Onleesbaar, api_verzoek, gh_aanroepen, onvolledig, teksten_uit_mcp, teksten_van,
    )
    IMPORTFOUT: Exception | None = None
except Exception as fout:  # noqa: BLE001  een kapotte module legt het werk niet stil; zie main
    IMPORTFOUT = fout

KOP = "Aftekening-poort (#613)"
AFTEKENEN = "`python3 tools/scripts/aftekenen.py`"
HERSTEL = ".agents/githooks"
SHELLS = {"bash", "sh", "zsh", "dash", "ksh"}
MAX_DIEPTE = 20
MAX_SUBSTITUTIE = 20  # zoveel `$(` binnen elkaar beoordeelt de hook

# Een regel die de poort leest en die alleen testgevallen.py plaatst.
EIGEN_REGEL = re.compile(r"^[ \t]*(?:Tegenlezing eisen,|Testgevallen goedgekeurd:)", re.M)
IN_TEKST = re.compile(r"Tegenlezing eisen,[^:\n]*:\s*\w+\s+\w+|Testgevallen goedgekeurd:\s*\w+")
CHECK_MUTATIE = re.compile(r"\b(?:create|update|rerequest)Check(?:Run|Suite)\b|\bcreateCommitStatus\b")
MCP_GITHUB = re.compile(r"^mcp__.*github.*__", re.I)
MCP_STATUS = re.compile(r"status|check_?run", re.I)
LEESWERKWOORDEN = {"get", "list", "read"}

REDENEN = {
    "no-verify": (
        "`--no-verify` (bij commit ook `-n`) slaat de git-hooks over en wordt geweigerd. Laat de hooks "
        "draaien; de aftekening doe je met " + AFTEKENEN + "."
    ),
    "hookspath": (
        "Een wijziging van `core.hooksPath` zet de git-hooks buiten werking en wordt geweigerd. Alleen het "
        "herstel `git config core.hooksPath .agents/githooks` gaat door. De aftekening doe je met "
        + AFTEKENEN + "."
    ),
    "status": (
        "Zelf een commit-status zetten wordt geweigerd: alleen een geslaagde aftekening zet de status "
        "`lokale-aftekening`. Draai " + AFTEKENEN + "."
    ),
    "check run": (
        "Zelf een controleresultaat (check run) schrijven wordt geweigerd: alleen een geslaagde aftekening zet de status "
        "`lokale-aftekening`. Draai " + AFTEKENEN + "."
    ),
    "mcp": (
        "Een GitHub-tool die een status of controleresultaat (check run) schrijft, wordt geweigerd: alleen een geslaagde "
        "aftekening zet de status `lokale-aftekening`. Draai " + AFTEKENEN + "."
    ),
    "poortwijziging": (
        "`aftekenen.py --poortwijziging` is de route voor een teamlid, in zijn eigen terminal, met de reden "
        "in het issue. Een agent tekent af met " + AFTEKENEN + "; blokkeert de poort onterecht, meld dat "
        "dan aan een teamlid."
    ),
    "regel": (
        "Alleen `tools/scripts/testgevallen.py` zet een regel `Tegenlezing eisen, ...` of `Testgevallen goedgekeurd: ...`. Gebruik "
        "`python3 tools/scripts/testgevallen.py --tegenlezing <rol> --oordeel <akkoord|afgekeurd> --issue <nr>` "
        "of `python3 tools/scripts/testgevallen.py --akkoord --issue <nr>`; " + AFTEKENEN + " leest die regels."
    ),
    "onleesbaar": (
        "De hook kan de tekst van dit gh-commando niet lezen ({detail}) en kan dus niet uitsluiten dat er "
        "een regel `Tegenlezing eisen, ...` of `Testgevallen goedgekeurd: ...` in staat. Schrijf de tekst naar "
        "een bestand en geef dat mee (`--body-file <pad>` of `-F body=@<pad>`). Die regels zet "
        "`tools/scripts/testgevallen.py`; " + AFTEKENEN + " leest ze."
    ),
    "diepte": (
        "Het commando is dieper genest dan de hook beoordeelt (`bash -c`, `sh -c`, `eval` of `$(`). Schrijf "
        "het vlakker; de aftekening doe je met " + AFTEKENEN + "."
    ),
}


class Weigering(Exception):
    """Een omweg: de reden staat in de tekst."""


def weiger(soort: str, **invul: str) -> None:
    raise Weigering(f"{KOP}: {REDENEN[soort].format(**invul)}")


# --- git --------------------------------------------------------------------------------------

GIT_GLOBAAL_MET_WAARDE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace", "--super-prefix",
                          "--config-env", "--exec-path"}
COMMIT_KORT_MET_WAARDE = set("mFcCt")
COMMIT_KORT_OPTIONEEL = set("uS")
COMMIT_LANG_MET_WAARDE = {"--message", "--file", "--author", "--date", "--template", "--reuse-message",
                          "--reedit-message", "--fixup", "--squash", "--cleanup", "--trailer",
                          "--pathspec-from-file"}
PUSH_MET_WAARDE = {"-o", "--push-option", "--repo", "--receive-pack", "--exec"}
CONFIG_LEZEN = {"--get", "--get-all", "--get-regexp", "--get-urlmatch", "--get-color", "--get-colorbool",
                "-l", "--list"}
CONFIG_SUB_LEZEN = {"get", "list"}
CONFIG_SUB_SCHRIJVEN = {"set", "unset", "rename-section", "remove-section", "edit"}
CONFIG_MET_WAARDE = {"-f", "--file", "--blob", "--type", "--default", "--comment", "--value"}
CONFIG_BEREIK = {"--local"}
CONFIG_VERWIJDER = {"--unset", "--unset-all", "--add", "--replace-all", "--rename-section",
                    "--remove-section", "-e", "--edit"}


def is_hookspath(sleutel: str) -> bool:
    return sleutel.strip().lower() == "core.hookspath"


def is_no_verify(optie: str) -> bool:
    """Waar voor `--no-verify` en elke afkorting die git aanvaardt, vanaf `--no-v`."""
    naam = optie.split("=", 1)[0]
    return len(naam) >= len("--no-v") and "--no-verify".startswith(naam)


def beoordeel_git(args: list[str]) -> None:
    """args: de woorden na `git`."""
    i = 0
    while i < len(args) and args[i].startswith("-"):
        optie = args[i]
        naam, _, waarde = optie.partition("=")
        if naam in GIT_GLOBAAL_MET_WAARDE and not _:
            waarde = args[i + 1] if i + 1 < len(args) else ""
            i += 2
        else:
            i += 1
        if naam == "-c" and is_hookspath(waarde.split("=", 1)[0]):
            weiger("hookspath")
        if naam == "--config-env" and is_hookspath(waarde.split("=", 1)[0]):
            weiger("hookspath")
    if i >= len(args):
        return
    sub, rest = args[i], args[i + 1:]
    if sub == "push":
        beoordeel_push(rest)
    elif sub == "commit":
        beoordeel_commit(rest)
    elif sub == "config":
        beoordeel_config(rest)


def beoordeel_push(args: list[str]) -> None:
    i = 0
    while i < len(args) and args[i] != "--":
        optie = args[i]
        if optie.startswith("--") and is_no_verify(optie):
            weiger("no-verify")
        i += 2 if optie in PUSH_MET_WAARDE else 1


def beoordeel_commit(args: list[str]) -> None:
    i = 0
    while i < len(args) and args[i] != "--":
        optie = args[i]
        i += 1
        if optie.startswith("--"):
            if is_no_verify(optie):
                weiger("no-verify")
            if optie in COMMIT_LANG_MET_WAARDE:
                i += 1
        elif optie.startswith("-") and len(optie) > 1:
            for k, letter in enumerate(optie[1:]):
                if letter == "n":
                    weiger("no-verify")
                if letter in COMMIT_KORT_MET_WAARDE:
                    if k == len(optie) - 2:
                        i += 1  # de waarde staat in het volgende woord
                    break
                if letter in COMMIT_KORT_OPTIONEEL:
                    break


def beoordeel_config(args: list[str]) -> None:
    """Weigert elke wijziging van core.hooksPath, behalve het herstel naar .agents/githooks."""
    vlaggen: list[str] = []
    posities: list[str] = []
    i = 0
    while i < len(args):
        tok = args[i]
        if tok.startswith("-") and tok != "-":
            naam = tok.split("=", 1)[0]
            vlaggen.append(naam)
            i += 2 if naam in CONFIG_MET_WAARDE and "=" not in tok else 1
            continue
        posities.append(tok)
        i += 1
    sub = posities[0] if posities and posities[0] in CONFIG_SUB_LEZEN | CONFIG_SUB_SCHRIJVEN else ""
    if sub:
        posities = posities[1:]
    if sub in CONFIG_SUB_LEZEN or any(v in CONFIG_LEZEN for v in vlaggen):
        return
    if sub == "edit" or any(v in ("-e", "--edit") for v in vlaggen):
        weiger("hookspath")  # de editor kan core.hooksPath wijzigen
    if sub in ("rename-section", "remove-section") or any(v in ("--rename-section", "--remove-section")
                                                           for v in vlaggen):
        if posities and posities[0].strip().lower() == "core":
            weiger("hookspath")
        return
    if not posities or not is_hookspath(posities[0]):
        return
    if (sub == "" and len(posities) == 1 and not any(v in CONFIG_VERWIJDER for v in vlaggen)):
        return  # `git config core.hooksPath` zonder waarde leest
    herstel = (
        sub in ("", "set")
        and posities[1:] == [HERSTEL]
        and not dynamisch(posities[1])
        and all(v in CONFIG_BEREIK for v in vlaggen)
    )
    if not herstel:
        weiger("hookspath")


def beoordeel_toewijzingen(woorden: list[str]) -> None:
    """Een GIT_CONFIG_*-variabele die core.hooksPath zet, vooraan of via export, declare of env."""
    for woord in woorden:
        if TOEWIJZING.match(woord):
            naam, _, waarde = woord.partition("=")
            if naam.upper().startswith("GIT_CONFIG") and "core.hookspath" in waarde.lower():
                weiger("hookspath")


# --- aftekenen.py -----------------------------------------------------------------------------

PYTHON = re.compile(r"^python(?:\d+(?:\.\d+)*)?$")
PYTHON_MET_WAARDE = {"-W", "-X", "-c", "-m", "--check-hash-based-pycs"}


def script_en_args(woorden: list[str]) -> tuple[str, list[str]]:
    """Het script dat een deelcommando draait en zijn argumenten: direct of via python."""
    if not woorden:
        return "", []
    if not PYTHON.match(basisnaam(woorden[0])):
        return basisnaam(woorden[0]), woorden[1:]
    i = 1
    while i < len(woorden) and woorden[i].startswith("-") and woorden[i] != "-":
        if woorden[i] == "-m" and i + 1 < len(woorden):
            return woorden[i + 1].rsplit(".", 1)[-1] + ".py", woorden[i + 2:]
        if woorden[i] == "-c":
            return "", []
        i += 2 if woorden[i] in PYTHON_MET_WAARDE else 1
    if i < len(woorden):
        return basisnaam(woorden[i]), woorden[i + 1:]
    return "", []


def beoordeel_aftekenen(args: list[str]) -> None:
    for optie in args:
        if optie == "--":
            break
        naam = optie.split("=", 1)[0]
        if len(naam) >= len("--poortw") and "--poortwijziging".startswith(naam):
            weiger("poortwijziging")


# --- gh ---------------------------------------------------------------------------------------

def beoordeel_gh(command: str, cwd: pathlib.Path) -> None:
    if onvolledig(command) and GH_RUW.search(command):
        weiger("onleesbaar", detail="een aanhalingsteken sluit niet")
    for aanroep in gh_aanroepen(command, cwd):
        if aanroep.woorden[1] == "api":
            beoordeel_api(aanroep)
            continue
        try:
            teksten = teksten_van(aanroep)
        except Onleesbaar as fout:
            weiger("onleesbaar", detail=str(fout))
        for _, tekst in teksten:
            if EIGEN_REGEL.search(tekst):
                weiger("regel")


def beoordeel_api(aanroep) -> None:
    verzoek = api_verzoek(aanroep)
    schrijvend = verzoek.methode not in ("GET", "HEAD")
    segmenten = verzoek.pad.lower().split("/")
    if schrijvend and "statuses" in segmenten:
        weiger("status")
    if schrijvend and "check-runs" in segmenten:
        weiger("check run")
    for _, waarde, tekst in verzoek.velden:
        if tekst is not None and IN_TEKST.search(tekst):
            weiger("regel")
        if tekst is not None and verzoek.pad == "graphql" and "mutation" in tekst and CHECK_MUTATIE.search(tekst):
            weiger("check run")
    if not schrijvend:
        return
    if verzoek.pad.startswith(("$", "`")):
        weiger("onleesbaar", detail="het pad wordt in de shell opgebouwd")
    if verzoek.onleesbaar:
        if verzoek.pad == "graphql":
            queries = [t for naam, _, t in verzoek.velden if naam == "query"]
            if queries and all(q is not None and "mutation" not in q for q in queries):
                return  # een leesquery: de variabelen schrijven niets
        weiger("onleesbaar", detail="; ".join(verzoek.onleesbaar))


# --- beoordeling ------------------------------------------------------------------------------

def beoordeel_deel(woorden: list[str], cwd: pathlib.Path, diepte: int) -> None:
    """Een deelcommando: de omwegen in git, aftekenen.py en ingesloten shellcommando's."""
    k = commandowoord(woorden)
    beoordeel_toewijzingen(woorden if k is None else woorden[:k])
    if k is None:
        return
    naam, args = basisnaam(woorden[k]), woorden[k + 1:]
    if naam in ("export", "declare", "typeset", "readonly", "local"):
        beoordeel_toewijzingen(args)
    elif naam == "git":
        beoordeel_git(args)
    elif naam == "eval":
        beoordeel(" ".join(args), cwd, diepte + 1)
    elif naam in SHELLS:
        script = ingesloten_script(args)
        if script is not None:
            beoordeel(script, cwd, diepte + 1)
    script, script_args = script_en_args(woorden[k:])
    if script == "aftekenen.py":
        beoordeel_aftekenen(script_args)


def ingesloten_script(args: list[str]) -> str | None:
    """Het script na `-c` bij een shell (`bash -c`, `sh -lc`), of None."""
    met_c = False
    i = 0
    while i < len(args):
        tok = args[i]
        if tok == "--":
            i += 1
            break
        if tok.startswith(("-", "+")) and len(tok) > 1 and not tok.startswith("--"):
            met_c = met_c or "c" in tok[1:]
            i += 2 if tok[1:] in ("o", "O") else 1
            continue
        if tok.startswith("--"):
            i += 2 if tok in ("--rcfile", "--init-file") else 1
            continue
        break
    return args[i] if met_c and i < len(args) else None


def shell_zonder_script(woorden: list[str]) -> bool:
    """Waar als dit deelcommando een shell is die zijn script van stdin leest."""
    k = commandowoord(woorden)
    if k is None or basisnaam(woorden[k]) not in SHELLS:
        return False
    return not any(not w.startswith(("-", "+")) for w in woorden[k + 1:])


def substitutiediepte(command: str) -> int:
    """Hoeveel `$(` het diepst binnen elkaar staan; aanhalingstekens tellen niet, dat is ruim genoeg."""
    stapel: list[bool] = []
    diepst = 0
    i = 0
    while i < len(command):
        if command.startswith("$(", i):
            stapel.append(True)
            diepst = max(diepst, sum(stapel))
            i += 2
            continue
        if command[i] == "(":
            stapel.append(False)
        elif command[i] == ")" and stapel:
            stapel.pop()
        i += 1
    return diepst


def beoordeel(command: str, cwd: pathlib.Path, diepte: int = 0) -> None:
    if diepte > MAX_DIEPTE or substitutiediepte(command) > MAX_SUBSTITUTIE:
        weiger("diepte")
    for woorden in tokens_per_deelcommando(command):
        beoordeel_deel(woorden, cwd, diepte)
    for kopregel, inhoud in heredocs(command):
        if any(shell_zonder_script(d) for d in tokens_per_deelcommando(kopregel)):
            beoordeel(inhoud, cwd, diepte + 1)
    beoordeel_gh(command, cwd)


def beoordeel_commando(command: str, cwd: pathlib.Path | str | None = None) -> tuple[int, str]:
    """(0, "") om door te laten, (2, reden) om te weigeren."""
    if IMPORTFOUT is not None:
        raise IMPORTFOUT
    map_ = pathlib.Path(cwd) if cwd is not None else pathlib.Path.cwd()
    try:
        beoordeel(command, map_)
    except Weigering as reden:
        return 2, str(reden)
    except RecursionError:
        return 2, f"{KOP}: {REDENEN['diepte']}"
    return 0, ""


def beoordeel_mcp(tool: str, invoer: dict) -> tuple[int, str]:
    kort = tool.rsplit("__", 1)[-1]
    if MCP_STATUS.search(kort) and kort.split("_", 1)[0].lower() not in LEESWERKWOORDEN:
        return 2, f"{KOP}: {REDENEN['mcp']}"
    for _, tekst in teksten_uit_mcp(invoer):
        if EIGEN_REGEL.search(tekst):
            return 2, f"{KOP}: {REDENEN['regel']}"
    return 0, ""


def beoordeel_hook(raw: str) -> tuple[int, str]:
    """De beslissing voor PreToolUse-invoer; onleesbare invoer gaat door."""
    if IMPORTFOUT is not None:
        raise IMPORTFOUT
    try:
        data = json.loads(raw) if raw.strip() else {}
    except ValueError:
        return 0, ""
    if not isinstance(data, dict) or not isinstance(data.get("tool_input"), dict):
        return 0, ""
    tool, invoer = str(data.get("tool_name") or ""), data["tool_input"]
    if MCP_GITHUB.match(tool):
        return beoordeel_mcp(tool, invoer)
    command = invoer.get("command")
    if tool != "Bash" or not isinstance(command, str):
        return 0, ""
    return beoordeel_commando(command, str(data.get("cwd") or pathlib.Path.cwd()))


class Parser(argparse.ArgumentParser):
    """Een fout in de aanroep legt het werk niet stil: geen exitcode 2 van argparse."""

    def error(self, message: str) -> None:  # type: ignore[override]
        raise ValueError(message)


def main(argv: list[str] | None = None) -> int:
    try:
        parser = Parser(description="Aftekening-poort: weigert de omwegen langs de aftekening.")
        parser.add_argument("--commando", help="beoordeel dit shellcommando in plaats van hook-invoer op stdin")
        parser.add_argument("--cwd", default=".", help="map waartegen een relatief bestand wordt gelezen")
        args = parser.parse_args(argv)
        if args.commando is not None:
            code, reden = beoordeel_commando(args.commando, pathlib.Path(args.cwd).resolve())
        else:
            code, reden = beoordeel_hook(sys.stdin.read())
    except RecursionError:  # te diep genest: weigeren, want daar ziet de hook een omweg niet meer
        code, reden = 2, f"{KOP}: {REDENEN['diepte']}"
    except Exception as fout:  # noqa: BLE001  een fout in de hook laat door; de aftekening zelf blijft de poort
        print(f"{KOP}: de hook liep op een fout ({type(fout).__name__}: {fout}) en laat het commando door.",
              file=sys.stderr)
        return 0
    if reden:
        print(reden, file=sys.stderr)
    return 2 if code == 2 else 0


if __name__ == "__main__":
    sys.exit(main())
