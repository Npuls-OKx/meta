"""De tekst die een gh-schrijfcommando of een GitHub-tool via MCP naar GitHub stuurt.

Gedeeld door kopcontrole-github.py (#602) en aftekening-poort.py (#613), zodat beide hooks dezelfde
tekst zien. De ontleding van de shellregel komt uit commandopositie.py (`tokens_per_deelcommando`).

- `teksten_uit_commando(command, cwd)`: per gh-schrijfcommando de teksten als (naam, inhoud), ook uit
  een bestand (`--body-file`, `-F body=@pad`, `--input`) en uit een heredoc in hetzelfde commando.
- `gh_aanroepen(command, cwd)`: de gh-aanroepen in een regel, elk met de map waarin hij draait.
- `api_verzoek(aanroep)`: van een `gh api`-aanroep de methode, het pad en elke veldwaarde.
- `teksten_uit_mcp(tool_input)`: de tekst van een GitHub-tool via MCP.

Een tekst die niet te lezen is (stdin, een $VAR, een $(...), een bestand dat nog niet bestaat of in
hetzelfde commando wordt geschreven) geeft `Onleesbaar`; de hook beslist wat hij daarmee doet.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
from typing import NamedTuple

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from commandopositie import (  # noqa: E402  gedeelde parser
    basisnaam, commandowoord, dynamisch, onvolledig, tokens_per_deelcommando,
)

# Ruwe herkenning voor een commando dat niet betrouwbaar te ontleden is (een aanhalingsteken dat niet sluit).
GH_GLOBAAL = r"(?:(?:-R|--repo)(?:\s+|=)\S+\s+)?"
GH_RUW = re.compile(r"\bgh\s+" + GH_GLOBAAL + r"(?:issue|pr|release|api)\b")
# Per subcommando en actie: de vlaggen met letterlijke tekst en de vlaggen met een bestand.
VLAGGEN = {
    ("issue", "create"): (("--body", "-b"), ("--body-file", "-F")),
    ("issue", "comment"): (("--body", "-b"), ("--body-file", "-F")),
    ("issue", "edit"): (("--body", "-b"), ("--body-file", "-F")),
    ("issue", "close"): (("--comment", "-c"), ()),
    ("pr", "create"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "edit"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "comment"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "review"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "merge"): (("--body", "-b"), ("--body-file", "-F")),
    ("pr", "close"): (("--comment", "-c"), ()),
    ("release", "create"): (("--notes", "-n"), ("--notes-file", "-F")),
    ("release", "edit"): (("--notes", "-n"), ("--notes-file", "-F")),
}
# Opties van `gh api` die een waarde meenemen, naast de velden en --input.
API_MET_WAARDE = ("-H", "--header", "-q", "--jq", "-t", "--template", "--hostname", "--cache", "-p", "--preview")
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1([^\n]*)\n(.*?)\n[ \t]*\2[ \t]*(?=\n|$)", re.S)
DOEL = re.compile(r"(>>|>|\btee\s+-a\s+|\btee\s+)\s*(\S+)")
# Een bestand dat in hetzelfde commando wordt geschreven, bestaat bij het toetsen nog in zijn oude vorm.
SCHRIJFDOEL = re.compile(r"(?:>>?|\btee\s+(?:-a\s+)?)\s*['\"]?([^\s'\";&|<>]+)")


class Onleesbaar(Exception):
    """Het commando schrijft naar GitHub, maar de tekst is niet te lezen."""


class Bronnen(NamedTuple):
    """Wat het commando zelf aan bestanden schrijft: via een heredoc (leesbaar) of anders (onleesbaar)."""
    heredocs: dict[str, str]
    geschreven: set[str]


class GhAanroep(NamedTuple):
    """Een gh-aanroep: `gh`, het subcommando en de rest, met de map waarin hij draait."""
    woorden: list[str]
    cwd: pathlib.Path
    bronnen: Bronnen


class ApiVerzoek(NamedTuple):
    """Een `gh api`-aanroep: methode, pad en de veldwaarden als (naam, waarde, gelezen tekst of None)."""
    methode: str
    pad: str
    velden: list[tuple[str, str, str | None]]
    onleesbaar: list[str]


def heredoc_bestanden(command: str) -> tuple[str, dict[str, str]]:
    """Het commando zonder heredoc-inhoud, en per doelbestand de tekst die een heredoc erin schrijft."""
    bestanden: dict[str, str] = {}

    def vervang(m: re.Match[str]) -> str:
        begin = command.rfind("\n", 0, m.start()) + 1
        regel = command[begin:m.start()] + m.group(3)
        doel = DOEL.search(regel)
        if doel and doel.group(1).strip() in (">", "tee"):
            bestanden[doel.group(2).strip("'\"")] = m.group(4) + "\n"
        return "<<" + m.group(2) + m.group(3)

    return HEREDOC.sub(vervang, command), bestanden


def bronnen_van(command: str) -> Bronnen:
    zonder, heredocs = heredoc_bestanden(command)
    return Bronnen(heredocs, {m.group(1) for m in SCHRIJFDOEL.finditer(zonder)} - set(heredocs))


def lees_bestand(pad: str, cwd: pathlib.Path, bronnen: Bronnen) -> str:
    if pad in ("-", "/dev/stdin"):
        raise Onleesbaar("de tekst komt van stdin")
    if dynamisch(pad):
        raise Onleesbaar(f"het pad {pad} wordt in de shell opgebouwd")
    if pad in bronnen.heredocs:
        return bronnen.heredocs[pad]
    if pad in bronnen.geschreven:
        raise Onleesbaar(f"het bestand {pad} wordt in hetzelfde commando geschreven")
    bestand = pathlib.Path(pad).expanduser()
    bestand = bestand if bestand.is_absolute() else cwd / bestand
    if not bestand.is_file():
        raise Onleesbaar(f"het bestand {pad} bestaat nog niet")
    return bestand.read_text(encoding="utf-8")


def letterlijk(woord: str, waarde: str) -> str:
    """De waarde uit een woord, mits de shell er niets meer in invult."""
    if dynamisch(woord):
        raise Onleesbaar("de tekst wordt in de shell opgebouwd ($ of backtick)")
    return waarde


def gh_aanroepen(command: str, cwd: pathlib.Path | str) -> list[GhAanroep]:
    """De gh-aanroepen op een commandopositie, elk met de map waarin hij draait: een `cd <map>`
    eerder in de regel verzet die map."""
    cwd = pathlib.Path(cwd)
    bronnen = bronnen_van(command)
    uit: list[GhAanroep] = []
    for deel in tokens_per_deelcommando(command):
        k = commandowoord(deel)
        if k is None:
            continue
        if deel[k] == "cd" and k + 1 < len(deel):
            doel = pathlib.Path(deel[k + 1]).expanduser()
            cwd = doel if doel.is_absolute() else cwd / doel
            continue
        if basisnaam(deel[k]) != "gh":
            continue
        j = k + 1
        while j < len(deel) and (deel[j] in ("-R", "--repo") or deel[j].startswith("--repo=")):
            j += 1 if "=" in deel[j] else 2
        if j < len(deel) and deel[j] in ("issue", "pr", "api", "release"):
            uit.append(GhAanroep(["gh", *deel[j:]], cwd, bronnen))
    return uit


def waarde_van(args: list[str], i: int, namen: tuple[str, ...]) -> tuple[str | None, str, int]:
    """De waarde van een vlag op positie i (`--vlag x`, `--vlag=x`, `-bx`), het woord waar zij in
    staat, en de volgende positie; zonder vlag op die positie (None, '', i)."""
    tok = args[i]
    for naam in namen:
        if tok == naam:
            if i + 1 >= len(args):
                raise Onleesbaar(f"{naam} zonder waarde")
            return args[i + 1], args[i + 1], i + 2
        if naam.startswith("--") and tok.startswith(naam + "="):
            return tok[len(naam) + 1:], tok, i + 1
        if not naam.startswith("--") and tok.startswith(naam) and len(tok) > len(naam):
            return tok[len(naam):], tok, i + 1
    return None, "", i


def api_verzoek(aanroep: GhAanroep) -> ApiVerzoek:
    """Methode, pad en veldwaarden van een `gh api`-aanroep. Een veld met `@pad` (bij -F/--field) en
    --input worden gelezen; wat niet te lezen is, staat met de reden in `onleesbaar`."""
    args = aanroep.woorden[2:]
    methode, pad = "", ""
    velden: list[tuple[str, str, str | None]] = []
    onleesbaar: list[str] = []
    met_invoer = False

    def lees(naam: str, woord: str, waarde: str, bestand: bool) -> None:
        try:
            if bestand and waarde.startswith("@"):
                tekst = lees_bestand(waarde[1:], aanroep.cwd, aanroep.bronnen)
            else:
                tekst = letterlijk(woord, waarde)
        except Onleesbaar as fout:
            onleesbaar.append(f"{naam}: {fout}")
            tekst = None
        velden.append((naam, waarde, tekst))

    i = 0
    while i < len(args):
        tok = args[i]
        for vlaggen, bestand in ((("--raw-field", "-f"), False), (("--field", "-F"), True)):
            w, woord, j = waarde_van(args, i, vlaggen)
            if w is not None:
                naam, _, waarde = w.partition("=")
                lees(naam, woord, waarde, bestand)
                i = j
                break
        else:
            w, woord, j = waarde_van(args, i, ("--input",))
            if w is not None:
                met_invoer = True
                lees("--input", woord, "@" + w, True)
                i = j
                continue
            w, woord, j = waarde_van(args, i, ("-X", "--method"))
            if w is not None:
                methode = w.upper()
                i = j
                continue
            if tok in API_MET_WAARDE:
                i += 2
                continue
            if not pad and not tok.startswith("-"):
                pad = tok
            i += 1
    if not methode:
        methode = "POST" if velden or met_invoer else "GET"
    return ApiVerzoek(methode, pad, velden, onleesbaar)


def teksten_van(aanroep: GhAanroep) -> list[tuple[str, str]]:
    """De teksten (naam, inhoud) die een gh-aanroep naar GitHub stuurt."""
    woorden, cwd, bronnen = aanroep.woorden, aanroep.cwd, aanroep.bronnen
    sub = woorden[1]
    actie = woorden[2] if len(woorden) > 2 else ""
    if sub == "api":
        return teksten_van_api(woorden[2:], cwd, bronnen)
    if (sub, actie) not in VLAGGEN:
        return []
    tekstvlaggen, bestandvlaggen = VLAGGEN[(sub, actie)]
    args = woorden[3:]
    uit, i = [], 0
    while i < len(args):
        w, woord, j = waarde_van(args, i, bestandvlaggen) if bestandvlaggen else (None, "", i)
        if w is not None:
            uit.append((w, lees_bestand(w, cwd, bronnen)))
            i = j
            continue
        w, woord, j = waarde_van(args, i, tekstvlaggen)
        if w is not None:
            uit.append((tekstvlaggen[0], letterlijk(woord, w)))
            i = j
            continue
        i += 1
    return uit


def teksten_van_api(args: list[str], cwd: pathlib.Path, bronnen: Bronnen) -> list[tuple[str, str]]:
    """De body van een `gh api`-aanroep; een GraphQL-mutatie is niet als tekst te lezen."""
    uit, i = [], 0
    while i < len(args):
        w, woord, j = waarde_van(args, i, ("--raw-field", "-f"))
        if w is not None:
            if w.startswith("body="):
                uit.append(("body", letterlijk(woord, w[5:])))
            elif w.startswith("query=") and "mutation" in w:
                raise Onleesbaar("een GraphQL-mutatie; gebruik gh issue of gh pr met --body-file")
            i = j
            continue
        w, woord, j = waarde_van(args, i, ("--field", "-F"))
        if w is not None:
            if w.startswith("query=") and "mutation" in w:
                raise Onleesbaar("een GraphQL-mutatie; gebruik gh issue of gh pr met --body-file")
            if w.startswith("body="):
                v = w[5:]
                uit.append((v[1:], lees_bestand(v[1:], cwd, bronnen)) if v.startswith("@") else ("body", letterlijk(woord, v)))
            i = j
            continue
        w, woord, j = waarde_van(args, i, ("--input",))
        if w is not None:
            try:
                data = json.loads(lees_bestand(w, cwd, bronnen))
            except ValueError as fout:
                raise Onleesbaar(f"--input {w} is geen JSON") from fout
            if isinstance(data, dict) and isinstance(data.get("body"), str):
                uit.append((w, data["body"]))
            i = j
            continue
        i += 1
    return uit


def teksten_uit_commando(command: str, cwd: pathlib.Path | str) -> list[tuple[str, str]]:
    """De teksten (naam, inhoud) die de gh-schrijfcommando's in een shellregel naar GitHub sturen."""
    if onvolledig(command) and GH_RUW.search(command):
        raise Onleesbaar("een aanhalingsteken sluit niet")
    uit: list[tuple[str, str]] = []
    for aanroep in gh_aanroepen(command, cwd):
        uit += teksten_van(aanroep)
    return uit


def teksten_uit_mcp(tool_input: dict) -> list[tuple[str, str]]:
    """De tekst die een GitHub-tool via MCP meestuurt: het veld `body`."""
    body = tool_input.get("body") if isinstance(tool_input, dict) else None
    return [("body", body)] if isinstance(body, str) else []
