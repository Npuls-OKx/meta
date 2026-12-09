"""Testgevallen die het agent-harnas tool-onafhankelijk houden.

Het harnas staat canoniek onder .agents/. Een tool sluit aan met een dunne adapter die daarnaar
wijst: voor Claude Code zijn dat de symlinks in .claude/ en de hook in .claude/settings.json.
Een map met de naam van een tool als bron van het harnas komt niet terug; zie het uitgangspunt
in AGENTS.md onder Agent-omgeving en issue #600.

Vier controles:

1. De map .cursor/ bestaat niet, en buiten de historische stukken wijst niets naar een pad onder
   .cursor/. Historisch zijn het CHANGELOG, de agent-artifacten, de meetingverslagen, het archief
   en de gegenereerde begrippenextractie. Externe skills blijven zoals gevendord.
2. Elke symlink in .claude/ wijst naar een map onder .agents/ die bestaat.
3. Elke rule in .agents/rules/ draagt een description, en laadt altijd (alwaysApply: true) of
   bij bepaalde bestanden (paths). Een rule met geen van beide laadt in Claude Code ongewild bij
   elke start. Een README hoort niet in die map, want Claude Code laadt elk .md als rule.
   De test leest wat git volgt; een nieuw bestand telt mee zodra het is toegevoegd.
4. De installatie-guard vraagt bevestiging bij een installatie en zwijgt bij elk ander commando,
   in het formaat van een PreToolUse-hook; .claude/settings.json wijst naar dat script.
"""

import json
import pathlib
import re
import subprocess
import sys
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
RULES = WORTEL / ".agents" / "rules"
GUARD = WORTEL / ".agents" / "hooks" / "guard-install.py"

# Een verwijzing naar een pad onder .cursor/: een grens ervoor, zodat self.cursor en
# style.cursor niet meetellen, en de schuine streep erna. Ook de vlag -a cursor van de
# skills-CLI telt, want die maakt de map .cursor/ opnieuw aan.
CURSOR_PAD = re.compile(r"(?<![A-Za-z0-9_])\.cursor/|-a cursor\b")

HISTORISCH = (
    "CHANGELOG.md",
    "architecture/agent-artifacts/",
    "architecture/meetings/",
    "archief/",
    "architecture/docs/specificatie/begrippen/begrippen-extractie.json",
    # Deze test zelf beschrijft het patroon.
    "tools/tests/test_harnas_tool_onafhankelijk.py",
)


def externe_skills() -> tuple[str, ...]:
    manifest = json.loads((WORTEL / ".agents" / "skills.json").read_text(encoding="utf-8"))
    skills = manifest["skills"]
    items = skills if isinstance(skills, list) else [dict(naam=k, **v) for k, v in skills.items()]
    return tuple(
        f".agents/skills/{item.get('naam') or item.get('name')}/"
        for item in items
        if item.get("type") == "extern"
    )


def verwijzingen_naar_cursor(pad: str, tekst: str) -> list[str]:
    """Geef per treffer 'pad:regel' terug."""
    return [f"{pad}:{nr}" for nr, regel in enumerate(tekst.splitlines(), 1) if CURSOR_PAD.search(regel)]


def metadatakop(tekst: str) -> dict[str, str]:
    if not tekst.startswith("---\n"):
        return {}
    kop = tekst[4:tekst.index("\n---", 4)]
    velden: dict[str, str] = {}
    sleutel = None
    for regel in kop.splitlines():
        if regel.startswith((" ", "-")) and sleutel:
            # Een YAML-lijst onder de sleutel, zoals paths met een glob per regel.
            velden[sleutel] = (velden[sleutel] + " " + regel.strip()).strip()
        elif ":" in regel:
            sleutel, waarde = regel.split(":", 1)
            sleutel = sleutel.strip()
            velden[sleutel] = waarde.strip()
    return velden


def guard(invoer: str) -> str:
    resultaat = subprocess.run(
        [sys.executable, str(GUARD)], input=invoer, capture_output=True, text=True, check=True
    )
    return resultaat.stdout.strip()


def bash(commando: str) -> str:
    return json.dumps({"tool_name": "Bash", "tool_input": {"command": commando}})


class TestGeenCursorMeer(unittest.TestCase):
    def test_given_repository_when_checked_then_no_cursor_directory(self):
        # given
        map_ = WORTEL / ".cursor"
        # when
        bestaat = map_.exists() or map_.is_symlink()
        # then
        self.assertFalse(bestaat, ".cursor/ hoort niet terug; het harnas staat onder .agents/")

    def test_given_tracked_files_when_scanned_then_no_path_under_cursor(self):
        # given
        bestanden = subprocess.run(
            ["git", "ls-files"], cwd=WORTEL, capture_output=True, text=True, check=True
        ).stdout.splitlines()
        uitzonderingen = HISTORISCH + externe_skills()
        # when
        treffers = []
        for pad in bestanden:
            if pad.startswith(uitzonderingen) or pad.endswith(".archimate"):
                continue
            bestand = WORTEL / pad
            if bestand.is_symlink() or not bestand.is_file():
                continue
            try:
                tekst = bestand.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            treffers += verwijzingen_naar_cursor(pad, tekst)
        # then
        self.assertEqual(treffers, [], "verwijs naar .agents/ in plaats van .cursor/")

    def test_given_python_attribute_when_scanned_then_no_hit(self):
        # given
        tekst = "self.cursor = y\nstyle.cursor = 'pointer'"
        # when
        treffers = verwijzingen_naar_cursor("voorbeeld.py", tekst)
        # then
        self.assertEqual(treffers, [])

    def test_given_reference_in_skill_when_scanned_then_file_and_line_reported(self):
        # given
        tekst = "Kop\n\nZie `.cursor/rules/schrijfstijl.mdc`."
        # when
        treffers = verwijzingen_naar_cursor(".agents/skills/x/SKILL.md", tekst)
        # then
        self.assertEqual(treffers, [".agents/skills/x/SKILL.md:3"])


    def test_given_cursor_flag_in_skills_command_when_scanned_then_hit(self):
        # given
        tekst = "npx skills add owner/repo -s x -a cursor -y --copy"
        # when
        treffers = verwijzingen_naar_cursor("AGENTS.md", tekst)
        # then
        self.assertEqual(treffers, ["AGENTS.md:1"])


class TestClaudeAdapter(unittest.TestCase):
    def test_given_claude_directory_when_symlinks_read_then_each_points_into_agents(self):
        # given
        links = [p for p in (WORTEL / ".claude").iterdir() if p.is_symlink()]
        # when
        doelen = {p.name: p.resolve() for p in links}
        # then
        self.assertEqual(sorted(doelen), ["commands", "rules", "skills"])
        for naam, doel in doelen.items():
            self.assertEqual(doel, (WORTEL / ".agents" / naam).resolve(), naam)
            self.assertTrue(doel.is_dir(), naam)

    def test_given_settings_when_read_then_bash_hook_runs_the_guard(self):
        # given
        settings = json.loads((WORTEL / ".claude" / "settings.json").read_text(encoding="utf-8"))
        # when
        commandos = [
            hook["command"]
            for regel in settings["hooks"]["PreToolUse"]
            if regel.get("matcher") == "Bash"
            for hook in regel["hooks"]
        ]
        # then
        self.assertTrue(any(".agents/hooks/guard-install.py" in c for c in commandos), commandos)
        self.assertTrue(GUARD.is_file())


class TestRules(unittest.TestCase):
    def test_given_rules_directory_when_listed_then_only_rules_with_load_condition(self):
        # given
        rules = sorted(RULES.iterdir())
        # when
        fouten = []
        for rule in rules:
            if rule.suffix != ".md" or rule.name.lower() == "readme.md":
                fouten.append(f"{rule.name}: hoort niet in .agents/rules/")
                continue
            kop = metadatakop(rule.read_text(encoding="utf-8"))
            if not kop.get("description"):
                fouten.append(f"{rule.name}: description ontbreekt")
            if kop.get("alwaysApply") != "true" and not kop.get("paths"):
                fouten.append(f"{rule.name}: alwaysApply: true of paths ontbreekt")
            if "globs" in kop:
                fouten.append(f"{rule.name}: globs leest Claude Code niet; gebruik paths")
        # then
        self.assertTrue(rules)
        self.assertEqual(fouten, [])


    def test_given_paths_as_yaml_list_when_header_read_then_paths_found(self):
        # given
        tekst = '---\ndescription: x\npaths:\n  - "**/*.md"\n  - "src/**"\n---\nTekst'
        # when
        kop = metadatakop(tekst)
        # then
        self.assertIn("**/*.md", kop["paths"])


class TestGuard(unittest.TestCase):
    def test_given_pip_install_when_guard_runs_then_asks_for_confirmation(self):
        # given
        invoer = bash("pip install requests")
        # when
        uitvoer = json.loads(guard(invoer))
        # then
        beslissing = uitvoer["hookSpecificOutput"]
        self.assertEqual(beslissing["hookEventName"], "PreToolUse")
        self.assertEqual(beslissing["permissionDecision"], "ask")
        self.assertIn("Dev Container", beslissing["permissionDecisionReason"])

    def test_given_ordinary_command_when_guard_runs_then_no_output(self):
        # given
        invoer = bash("git status")
        # when
        uitvoer = guard(invoer)
        # then
        self.assertEqual(uitvoer, "")

    def test_given_unreadable_input_when_guard_runs_then_no_output(self):
        # given
        invoer = "geen json"
        # when
        uitvoer = guard(invoer)
        # then
        self.assertEqual(uitvoer, "")

    def assert_vraagt(self, commando: str) -> None:
        uitvoer = guard(bash(commando))
        self.assertNotEqual(uitvoer, "", commando)
        self.assertEqual(json.loads(uitvoer)["hookSpecificOutput"]["permissionDecision"], "ask")

    def assert_zwijgt(self, commando: str) -> None:
        self.assertEqual(guard(bash(commando)), "", commando)

    def test_given_install_after_separator_when_guard_runs_then_asks(self):
        # given
        commandos = [
            "cd /tmp && pip install x",
            "true; npm ci",
            "false || uv add x",
            "(cd web && pnpm add x)",
            "echo klaar\npip3 install x",
        ]
        # when, then
        for commando in commandos:
            self.assert_vraagt(commando)

    def test_given_install_after_prefix_when_guard_runs_then_asks(self):
        # given
        commandos = [
            "python3 -m pip install x",
            "sudo npm install -g x",
            "PIP_INDEX_URL=https://example.org pip install x",
            "env FOO=1 yarn add x",
        ]
        # when, then
        for commando in commandos:
            self.assert_vraagt(commando)

    def test_given_install_named_in_quoted_text_when_guard_runs_then_no_output(self):
        # given
        commandos = [
            'gh issue comment 1 --body "pip install x gaf de vraag"',
            "git commit -m 'npm install toegevoegd'",
            'echo "zie: cd /tmp && pip install x"',
            "grep -rn 'pip install' docs/",
        ]
        # when, then
        for commando in commandos:
            self.assert_zwijgt(commando)

    def test_given_install_named_in_heredoc_when_guard_runs_then_no_output(self):
        # given
        commando = "cat > notitie.md <<'EOF'\npip install x\nEOF\ngh issue create --body-file notitie.md"
        # when, then
        self.assert_zwijgt(commando)



if __name__ == "__main__":
    unittest.main()
