#!/usr/bin/env python3
"""Lokale aftekening: de maker draait de controles zelf en zet bij succes een status op de commit.

Eindstand: een pull request toont de status `lokale-aftekening` op zijn laatste commit, en die
status staat er alleen als de vaste set controles op die commit slaagde. De controles draaien in
de dev-container (besluit opdrachtgever, 9 december 2026, issue #602).

De set, in deze volgorde:
1. testgevallen.py: per issue van het werk de lichte route, of op de zware route de poort op de
   vergrendelde testgevallen (#613, #614);
2. validate-docs.py op de markdown die sinds het afsplitspunt (merge-base) is gewijzigd;
3. kopcontrole.py --tegen <basis>: de koppen die op deze branch nieuw zijn;
4. python3 -m unittest discover -s tools/tests.

De issues van het werk komen uit het nummer vooraan de branchnaam en uit elk sluitwoord in de
beschrijving van de pull request. Zonder issue slaagt de aftekening niet.

De echte aftekening vraagt een schone, gepushte commit en een pull request. De basis komt uit die
pull request (`baseRefOid`); `--tegen` telt dan niet. De set draait in een tijdelijke kopie van de
commit (git worktree). De controle testgevallen draait met de code uit een kopie van de basis,
zodat een branch de poort niet kan bijsturen. Wijzigt de branch een poortbestand, dan weigert de
aftekening; een teamlid tekent zo'n wijziging af met `--poortwijziging`, en dan draait de hele set
met de versie van de branch. Na de set zet de aftekening bij een overgang van uitslag een
verloopregel in elk issue met een regel `Eisen:`. De status noemt de route: licht, zwaar, of beide.

Gebruik:
  python3 tools/scripts/aftekenen.py                  controles draaien en aftekenen
  python3 tools/scripts/aftekenen.py --droog          alleen de controles, in de werkmap, zonder status
  python3 tools/scripts/aftekenen.py --droog --tegen origin/main
  python3 tools/scripts/aftekenen.py --vingerafdruk   hash en leesoverzicht van de testgevallen
  python3 tools/scripts/aftekenen.py --poortwijziging een wijziging aan de poort aftekenen (teamlid)

Exitcodes: 0 = afgetekend (bij --droog: alle controles geslaagd), 1 = niet afgetekend.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from typing import Callable

CONTEXT = "lokale-aftekening"
WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
POORTSCRIPT = pathlib.Path("tools") / "scripts" / "testgevallen.py"
STANDAARD_TEGEN = "origin/dev"
Runner = Callable[..., "tuple[int, str]"]

# De poortbestanden: een wijziging hieraan tekent een teamlid af met --poortwijziging.
POORTBESTANDEN = (
    "tools/scripts/aftekenen.py",
    "tools/scripts/testgevallen.py",
    ".claude/settings.json",
    ".github/CODEOWNERS",
    ".devcontainer/devcontainer.json",
)
POORTMAPPEN = (".agents/hooks/", ".agents/githooks/")

# De flowstap uit okx-product-flow per controle; testgevallen noemt haar stap zelf.
FLOWSTAP = {"validate-docs": 5, "kopcontrole": 5, "unittest": 5}
STAP_IN_MELDING = re.compile(r"^#\d+ \(stap (\d+)\)", re.MULTILINE)
STAP_TESTGEVALLEN_ONBEKEND = 1
ZWAAR_IN_UITVOER = re.compile(r"^#\d+: testgevallen geslaagd", re.MULTILINE)
VERLOOPKOP = "## Aftekening"


def _laad_testgevallen():
    """De hulpfuncties uit testgevallen.py, die naast dit script staat."""
    spec = importlib.util.spec_from_file_location("testgevallen", pathlib.Path(__file__).resolve().parent / "testgevallen.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


tg = _laad_testgevallen()
LICHT_IN_UITVOER = re.compile(r"^#\d+: " + re.escape(tg.LICHTE_ROUTE), re.MULTILINE)


def run(cmd: list[str], cwd: pathlib.Path | str | None = None) -> tuple[int, str]:
    """Draai een commando (standaard in de wortel van de repository) en geef code en uitvoer terug."""
    try:
        resultaat = subprocess.run([str(c) for c in cmd], cwd=cwd or WORTEL, capture_output=True, text=True)
    except FileNotFoundError:
        return 127, f"commando niet gevonden: {cmd[0]}"
    return resultaat.returncode, (resultaat.stdout + resultaat.stderr).strip()

def json_vooraan(uit: str):
    """Lees het JSON-deel aan het begin van de uitvoer; gh zet soms een tip (hint) op stderr erachter."""
    data, _ = json.JSONDecoder().raw_decode(uit.lstrip())
    return data



# ---------------------------------------------------------------- issues en pull request


def haal_pull_request(run: Runner) -> tuple[dict | None, str]:
    """De pull request van de huidige branch, of None met de reden."""
    code, uit = run(["gh", "pr", "view", "--json", "number,url,body,baseRefOid,headRefOid"])
    if code != 0:
        return None, uit
    try:
        data = json_vooraan(uit)
    except ValueError:
        return None, f"onleesbaar antwoord van gh: {uit[:200]}"
    if not isinstance(data, dict):
        return None, f"onverwacht antwoord van gh: {uit[:200]}"
    return data, ""


def haal_branch(run: Runner) -> str:
    code, uit = run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    return uit.strip() if code == 0 else ""


def is_poortbestand(pad: str) -> bool:
    return pad in POORTBESTANDEN or pad.startswith(POORTMAPPEN)


def gewijzigde_poortbestanden(basis: str, run: Runner) -> tuple[list[str] | None, str]:
    """De poortbestanden die de branch sinds het afsplitspunt met de basis wijzigt."""
    code, afsplits = run(["git", "merge-base", basis, "HEAD"])
    if code != 0:
        return None, f"geen afsplitspunt met {basis} gevonden. {afsplits}"
    code, uit = run(["git", "diff", "--name-only", "-z", "--no-renames", afsplits.strip(), "HEAD"])
    if code != 0:
        return None, f"de lijst gewijzigde bestanden is niet op te halen. {uit}"
    return sorted(p for p in uit.split("\0") if p and is_poortbestand(p)), ""


# ---------------------------------------------------------------- de set


def controles(tegen: str, markdown: list[str], issues: list[int], poortscript: pathlib.Path | str,
              map_: pathlib.Path | str) -> list[tuple[str, list[str]]]:
    """De vaste set controles, met naam en commando, te draaien vanuit de wortel van de kopie."""
    poort = [sys.executable, str(poortscript)]
    for nummer in issues:
        poort += ["--issue", str(nummer)]
    set_: list[tuple[str, list[str]]] = [("testgevallen", [*poort, "--map", str(map_)])]
    if markdown:
        set_.append(("validate-docs", [sys.executable, "tools/scripts/validate-docs.py", *markdown]))
    set_.append(("kopcontrole", [sys.executable, "tools/scripts/kopcontrole.py", "--tegen", tegen]))
    set_.append(("unittest", [sys.executable, "-m", "unittest", "discover", "-s", "tools/tests", "-q"]))
    return set_


def flowstap(naam: str, uitvoer: str) -> int:
    if naam == "testgevallen":
        m = STAP_IN_MELDING.search(uitvoer)
        return int(m.group(1)) if m else STAP_TESTGEVALLEN_ONBEKEND
    return FLOWSTAP.get(naam, 5)


def route(uitvoer: str) -> str:
    """De route uit de uitvoer van testgevallen.py: lichte route, zware route, beide, of onbekend."""
    licht, zwaar = bool(LICHT_IN_UITVOER.search(uitvoer)), bool(ZWAAR_IN_UITVOER.search(uitvoer))
    if licht and zwaar:
        return "lichte en zware route"
    if licht:
        return "lichte route"
    return "zware route" if zwaar else "route onbekend"


def draai_set(tegen: str, map_: pathlib.Path | str, issues: list[int], poortscript: pathlib.Path | str,
              run: Runner, schrijf: Callable[[str], None],
              routes: list[str] | None = None) -> list[tuple[str, int]] | None:
    """Draai de set in map_; geef per gefaalde controle naam en flowstap, of None als de set niet kon starten.

    Met routes erbij komt daarin de route uit de uitvoer van de controle testgevallen."""
    code, basis = run(["git", "merge-base", tegen, "HEAD"], cwd=map_)
    if code != 0:
        schrijf(f"Niet afgetekend: geen afsplitspunt met {tegen} gevonden. {basis}")
        return None
    code, gewijzigd = run(["git", "diff", "--name-only", "-z", "--diff-filter=d", basis.strip(), "--", "*.md"],
                          cwd=map_)
    if code != 0:
        schrijf(f"Niet afgetekend: de lijst gewijzigde markdown is niet op te halen. {gewijzigd}")
        return None
    markdown = [p for p in gewijzigd.split("\0") if p]
    gefaald = []
    for naam, cmd in controles(tegen, markdown, issues, poortscript, map_):
        code, uit = run(cmd, cwd=map_)
        if naam == "testgevallen" and code == 0:
            gekozen = route(uit)
            schrijf(f"{naam}: geslaagd ({gekozen})")
            if routes is not None:
                routes.append(gekozen)
        else:
            schrijf(f"{naam}: {'geslaagd' if code == 0 else 'gefaald'}")
        if code != 0:
            schrijf(uit)
            gefaald.append((naam, flowstap(naam, uit)))
    return gefaald


# ---------------------------------------------------------------- verloopregel


def _is_verloopregel(c: dict) -> bool:
    regels = [r.strip() for r in str(c.get("body") or "").splitlines() if r.strip()]
    return bool(regels) and regels[0] == VERLOOPKOP


def vorige_uitslag_groen(comments: list[dict], run: Runner, cache: dict[str, bool]) -> bool | None:
    """Of de laatste geldige verloopregel groen was, of None zonder vorige.

    Een geldige verloopregel is een onbewerkte comment met de kop `## Aftekening` van een login met
    schrijfrechten; een ongeldige wordt overgeslagen."""
    for c in reversed(comments):
        if not _is_verloopregel(c) or not tg._onbewerkt(c):
            continue
        if not tg.heeft_schrijfrechten(tg._login(c), run, cache):
            continue
        return any(r.strip() == "Uitslag: geslaagd" for r in str(c.get("body") or "").splitlines())
    return None


def verloopregel(geslaagd: bool, eerste: tuple[str, int] | None, sha: str, pr_url: str) -> str:
    repo_url = pr_url.rsplit("/pull/", 1)[0]
    regels = [VERLOOPKOP, "", f"Uitslag: {'geslaagd' if geslaagd else 'gefaald'}"]
    if not geslaagd and eerste:
        regels.append(f"Eerste gefaalde controle: {eerste[0]} (stap {eerste[1]} van okx-product-flow)")
    regels += [f"Commit: {repo_url}/commit/{sha}", f"Pull request: {pr_url}"]
    return "\n".join(regels) + "\n"


def schrijf_verloop(issues: list[int], geslaagd: bool, eerste: tuple[str, int] | None, sha: str, pr_url: str,
                    run: Runner, schrijf: Callable[[str], None]) -> None:
    """Zet in elk issue met een regel `Eisen:` een verloopregel, alleen bij een overgang van uitslag."""
    cache: dict[str, bool] = {}
    for nummer in issues:
        ok, tekst = tg.haal_issuetekst(nummer, run)
        if not ok:
            schrijf(f"#{nummer}: verloopregel niet bijgewerkt, issuetekst niet op te halen: {tg._eenregelig(tekst)}")
            continue
        if not any(r.strip().startswith("Eisen:") for r in tekst.splitlines()):
            continue
        comments, fout = tg.haal_comments(nummer, run)
        if comments is None:
            schrijf(f"#{nummer}: verloopregel niet bijgewerkt, comments niet op te halen: {tg._eenregelig(fout)}")
            continue
        # Een overgang: groen na alles wat niet groen was, rood na groen of zonder vorige.
        vorige = vorige_uitslag_groen(comments, run, cache)
        if (geslaagd and vorige is True) or (not geslaagd and vorige is False):
            continue
        ok, uit = tg.plaats_comment(nummer, verloopregel(geslaagd, eerste, sha, pr_url), run)
        if ok:
            schrijf(f"#{nummer}: verloopregel gezet ({'geslaagd' if geslaagd else 'gefaald'}).")
        else:
            schrijf(f"#{nummer}: verloopregel niet geplaatst: {tg._eenregelig(uit)}")


# ---------------------------------------------------------------- de routes


def issues_van_het_werk(pr: dict | None, run: Runner) -> list[int]:
    return tg.issues_uit(haal_branch(run), str(pr.get("body") or "") if pr else None)


def melding_geen_issue(schrijf: Callable[[str], None], prefix: str) -> int:
    schrijf(f"{prefix}: geen issue gevonden in de branchnaam (`<nr>-<naam>`) of in een sluitwoord "
            f"(`Closes #<nr>`) in de pull request.")
    return 1


def vingerafdruk(run: Runner, schrijf: Callable[[str], None]) -> int:
    pr, reden = haal_pull_request(run)
    if pr is None:
        schrijf(f"Let op: geen pull request gevonden; alleen het issue uit de branch telt. {reden}".rstrip())
    issues = issues_van_het_werk(pr, run)
    if not issues:
        return melding_geen_issue(schrijf, "Niet geslaagd")
    cmd = [sys.executable, str(WORTEL / POORTSCRIPT), "--vingerafdruk"]
    for nummer in issues:
        cmd += ["--issue", str(nummer)]
    code, uit = run([*cmd, "--map", str(WORTEL)], cwd=WORTEL)
    if uit:
        schrijf(uit)
    return 0 if code == 0 else 1


def droog(tegen: str, run: Runner, schrijf: Callable[[str], None]) -> int:
    pr, reden = haal_pull_request(run)
    if pr is None:
        schrijf(f"Let op: geen pull request gevonden; alleen het issue uit de branch telt. {reden}".rstrip())
    issues = issues_van_het_werk(pr, run)
    if not issues:
        return melding_geen_issue(schrijf, "Niet geslaagd")
    gefaald = draai_set(tegen, WORTEL, issues, WORTEL / POORTSCRIPT, run, schrijf)
    if gefaald is None or gefaald:
        schrijf(f"Niet geslaagd: {', '.join(n for n, _ in gefaald) if gefaald else 'voorbereiding'}.")
        return 1
    schrijf("Alle controles geslaagd (droog: geen status gezet).")
    return 0


def maak_kopie(ref: str, kopieen: list[str], run: Runner) -> tuple[str | None, str]:
    """Een worktree-kopie van ref; de map staat in kopieen, ook als `worktree add` faalt."""
    kopie = tempfile.mkdtemp(prefix="aftekenen-")
    kopieen.append(kopie)
    code, uit = run(["git", "worktree", "add", "--detach", kopie, ref])
    if code != 0:
        return None, uit
    return kopie, ""


def ruim_kopieen_op(kopieen: list[str], run: Runner) -> None:
    """Verwijder elke kopie, ook een half aangemaakte, en ruim de worktree-administratie op."""
    for kopie in kopieen:
        run(["git", "worktree", "remove", "--force", kopie])
        shutil.rmtree(kopie, ignore_errors=True)
    run(["git", "worktree", "prune"])


def aftekenen(poortwijziging: bool, run: Runner, schrijf: Callable[[str], None]) -> int:
    code, uit = run(["git", "status", "--porcelain", "--untracked-files=no"])
    if code != 0 or uit:
        schrijf("Niet afgetekend: er staan wijzigingen die nog niet gecommit zijn.")
        return 1
    code, head = run(["git", "rev-parse", "HEAD"])
    head = head.strip()
    if code != 0:
        schrijf(f"Niet afgetekend: de commit is niet te bepalen. {head}")
        return 1
    code, op_github = run(["git", "branch", "-r", "--contains", head])
    if code != 0 or not op_github.strip():
        schrijf("Niet afgetekend: de commit staat nog niet op GitHub. Push eerst.")
        return 1
    pr, reden = haal_pull_request(run)
    if pr is None:
        schrijf(f"Niet afgetekend: geen pull request gevonden voor deze branch; de basis komt uit de pull "
                f"request. Open eerst een pull request, of draai --droog. {reden}".rstrip())
        return 1
    basis = str(pr.get("baseRefOid") or "")
    pr_url = str(pr.get("url") or "")
    if not basis:
        schrijf("Niet afgetekend: de pull request noemt geen basis (baseRefOid).")
        return 1
    issues = issues_van_het_werk(pr, run)
    if not issues:
        return melding_geen_issue(schrijf, "Niet afgetekend")

    poortpaden, fout = gewijzigde_poortbestanden(basis, run)
    if poortpaden is None:
        schrijf(f"Niet afgetekend: {fout}")
        return 1
    if poortpaden and not poortwijziging:
        schrijf(f"Niet afgetekend: poortbestanden gewijzigd: {', '.join(poortpaden)}. Een teamlid tekent een "
                f"wijziging aan de poort af met --poortwijziging, na een menselijke review.")
        return 1
    login = ""
    if poortwijziging:
        code, login = run(["gh", "api", "user", "-q", ".login"])
        login = login.strip()
        if code != 0 or not tg.LOGIN.match(login):
            schrijf(f"Niet afgetekend: de login voor de poortwijziging is niet te bepalen. {login}".rstrip())
            return 1

    kopieen: list[str] = []
    try:
        kopie, fout = maak_kopie(head, kopieen, run)
        if kopie is None:
            schrijf(f"Niet afgetekend: de kopie van de commit is niet te maken. {fout}")
            return 1
        if poortwijziging:
            poortscript = pathlib.Path(kopie) / POORTSCRIPT
        else:
            basiskopie, fout = maak_kopie(basis, kopieen, run)
            if basiskopie is None:
                schrijf(f"Niet afgetekend: de kopie van de basis is niet te maken. {fout}")
                return 1
            poortscript = pathlib.Path(basiskopie) / POORTSCRIPT
        routes: list[str] = []
        gefaald = draai_set(basis, kopie, issues, poortscript, run, schrijf, routes)
    finally:
        ruim_kopieen_op(kopieen, run)
    if gefaald is None:
        return 1
    if gefaald:
        schrijf(f"Niet afgetekend: {', '.join(n for n, _ in gefaald)} gefaald.")
        schrijf_verloop(issues, False, gefaald[0], head, pr_url, run, schrijf)
        return 1

    namen = "testgevallen, validate-docs, kopcontrole, unittest"
    gekozen = routes[0] if routes else "route onbekend"
    beschrijving = (f"poortwijziging, afgetekend door {login}, {gekozen}: {namen}" if poortwijziging
                    else f"Lokaal geslaagd, {gekozen}: {namen}")
    code, uit = run([
        "gh", "api", "-X", "POST", f"repos/{{owner}}/{{repo}}/statuses/{head}",
        "-f", "state=success", "-f", f"context={CONTEXT}",
        "-f", f"description={beschrijving}",
    ])
    if code != 0:
        schrijf(f"Controles geslaagd, maar de status kon niet gezet worden: {uit}. Draai de aftekening "
                f"opnieuw zodra GitHub weer antwoordt.")
        return 1
    schrijf(f"Afgetekend: status {CONTEXT} op {head[:12]}.")
    schrijf_verloop(issues, True, None, head, pr_url, run, schrijf)
    return 0


def main(argv: list[str] | None = None, run: Runner = run, schrijf: Callable[[str], None] = print) -> int:
    parser = argparse.ArgumentParser(description="Lokale aftekening van een commit.", allow_abbrev=False)
    parser.add_argument("--tegen", default=None,
                        help=f"bij --droog: ref waartegen gewijzigde bestanden en koppen tellen (standaard {STANDAARD_TEGEN})")
    parser.add_argument("--droog", action="store_true", help="alleen de controles draaien in de werkmap, geen status zetten")
    parser.add_argument("--vingerafdruk", action="store_true", help="hash en leesoverzicht van de testgevallen tonen")
    parser.add_argument("--poortwijziging", action="store_true", help="een wijziging aan de poort aftekenen (teamlid)")
    args = parser.parse_args(argv)
    if args.vingerafdruk:
        return vingerafdruk(run, schrijf)
    if args.droog:
        return droog(args.tegen or STANDAARD_TEGEN, run, schrijf)
    if args.tegen is not None:
        schrijf("Let op: --tegen telt alleen bij --droog; de basis komt uit de pull request.")
    return aftekenen(args.poortwijziging, run, schrijf)


if __name__ == "__main__":
    sys.exit(main())
