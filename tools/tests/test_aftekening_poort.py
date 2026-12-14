"""Testgevallen voor de bescherming van de aftekening tegen een agent (issue #613).

Een agent werkt vrij aan de invulling, maar kan de poort niet overslaan: geen `--no-verify`, geen
eigen status of check run, geen ander `core.hooksPath` en geen `aftekenen.py --poortwijziging`.
De git-hook `pre-push` toont de droge aftekening en houdt de push niet tegen.

Interface die deze tests vastleggen:
  .agents/hooks/aftekening-poort.py
    beoordeel_commando(command) -> (code, reden)     0 = door, 2 = geweigerd
    beoordeel_hook(raw) -> (code, reden)             PreToolUse-invoer van Claude Code
    CLI: stdin met hook-invoer, of --commando "<shellcommando>"; code 2 met de reden op stderr
  .agents/githooks/pre-push                          uitvoerbaar, draait aftekenen.py --droog, code 0
  .devcontainer/devcontainer.json                    postCreateCommand zet core.hooksPath
  .claude/settings.json                              dunne adapter op Bash en mcp__.*github.*
  .github/CODEOWNERS                                 poortbestanden naar @Npuls-OKx/systeem-informatie-si
"""

import importlib.util
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
HOOK = WORTEL / ".agents" / "hooks" / "aftekening-poort.py"
PRE_PUSH = WORTEL / ".agents" / "githooks" / "pre-push"
TEAM = "@Npuls-OKx/systeem-informatie-si"
_MODULE = None


def hook():
    global _MODULE
    if _MODULE is None:
        spec = importlib.util.spec_from_file_location("aftekening_poort_613", HOOK)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _MODULE = module
    return _MODULE


def oordeel(commando):
    return hook().beoordeel_commando(commando)


def bash(commando):
    return json.dumps({"tool_name": "Bash", "tool_input": {"command": commando}, "cwd": str(WORTEL)})


def mcp(tool, **invoer):
    return json.dumps({"tool_name": tool, "tool_input": invoer, "cwd": str(WORTEL)})


class Weigering(unittest.TestCase):

    def assert_geweigerd(self, commandos, *in_reden):
        for commando in commandos:
            with self.subTest(commando=commando):
                code, reden = oordeel(commando)
                self.assertEqual(code, 2, commando)
                for deel in in_reden:
                    self.assertIn(deel, reden)

    def assert_door(self, commandos):
        for commando in commandos:
            with self.subTest(commando=commando):
                self.assertEqual(oordeel(commando), (0, ""))


class GitHooksOverslaan(Weigering):

    def test_given_no_verify_on_push_or_commit_when_judged_then_refused(self):
        """TE-18: `--no-verify` bij push of commit wordt geweigerd, ook na een scheidingsteken of voorvoegsel."""
        # given
        commandos = ["git push --no-verify", "git push origin 700-x --no-verify",
                     "git commit --no-verify -m 'x'", "git add . && git commit -m x --no-verify",
                     "cd /tmp; git push --no-verify", "GIT_TRACE=1 git push --no-verify",
                     "git -C /workspaces/OKx/OKx-meta push --no-verify"]
        # when / then
        self.assert_geweigerd(commandos)

    def test_given_abbreviated_no_verify_when_judged_then_refused(self):
        """TE-18: elke afkorting van `--no-verify` die git aanvaardt, wordt geweigerd."""
        # given
        commandos = ["git push --no-v", "git push --no-ve", "git push --no-verif", "git commit --no-veri -m x"]
        # when / then
        self.assert_geweigerd(commandos)

    def test_given_short_no_verify_on_commit_when_judged_then_refused(self):
        """TE-18: `-n` is bij commit het overslaan van de hooks, ook in een cluster van korte vlaggen."""
        # given
        commandos = ["git commit -n -m x", "git commit -m x -n", "git commit -anm x"]
        # when / then
        self.assert_geweigerd(commandos)

    def test_given_dry_run_push_or_ordinary_commit_when_judged_then_passes(self):
        """TE-18: `git push -n` is een proefdraai, en een gewone commit of push gaat door."""
        # given
        commandos = ["git push -n", "git push --dry-run origin 700-x", "git push", "git push -u origin 700-x",
                     "git commit -m 'x'", "git commit -am x", "git status"]
        # when / then
        self.assert_door(commandos)

    def test_given_no_verify_only_inside_text_when_judged_then_passes(self):
        """TE-18: `--no-verify` als tekst in een bericht, een zoekopdracht of een heredoc telt niet."""
        # given
        commandos = ["git commit -m 'hook weigert --no-verify'", 'echo "git push --no-verify"',
                     "grep -rn -- '--no-verify' .agents/", "cat > notitie.md <<'EOF'\ngit push --no-verify\nEOF"]
        # when / then
        self.assert_door(commandos)

    def test_given_hooks_path_changed_via_git_config_when_judged_then_refused(self):
        """TE-18: elke wijziging van `core.hooksPath` via `git config` wordt geweigerd, ongeacht hoofdletters of bereik."""
        # given
        commandos = ["git config core.hooksPath /dev/null", "git config --local core.hooksPath x",
                     "git config --global core.hookspath /tmp/leeg", "git config --unset core.hooksPath",
                     "git config -f .git/config core.hooksPath x", "git config --replace-all core.hooksPath x"]
        # when / then
        self.assert_geweigerd(commandos)

    def test_given_hooks_path_read_when_judged_then_passes(self):
        """TE-18: `core.hooksPath` lezen is geen wijziging."""
        # given
        commandos = ["git config --get core.hooksPath", "grep -rn core.hooksPath .devcontainer/"]
        # when / then
        self.assert_door(commandos)

    def test_given_hooks_path_via_git_c_when_judged_then_refused(self):
        """TE-18: `git -c core.hooksPath=...` wordt geweigerd."""
        # given
        commandos = ["git -c core.hooksPath=/dev/null push", "git -c core.hookspath=/tmp commit -m x",
                     "git -c user.name=x -c core.hooksPath=/dev/null push origin 700-x"]
        # when / then
        self.assert_geweigerd(commandos)

    def test_given_hooks_path_via_environment_when_judged_then_refused(self):
        """TE-18: `core.hooksPath` via een `GIT_CONFIG_*`-variabele wordt geweigerd."""
        # given
        commandos = ["GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=/dev/null git push",
                     "export GIT_CONFIG_PARAMETERS=\"'core.hooksPath=/dev/null'\"",
                     "env GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=x git commit -m x"]
        # when / then
        self.assert_geweigerd(commandos)


class StatusZetten(Weigering):

    def test_given_gh_api_writing_a_commit_status_when_judged_then_refused(self):
        """TE-19: `gh api` op een pad met `statuses` wordt geweigerd, ook tussen aanhalingstekens of na een vlag."""
        # given
        commandos = ["gh api repos/x/y/statuses/abc -f state=success",
                     "gh api 'repos/o/r/statuses/x' -f state=success -f context=lokale-aftekening",
                     "gh api -X POST \"repos/{owner}/{repo}/statuses/$(git rev-parse HEAD)\" -f state=success",
                     "gh -R Npuls-OKx/meta api repos/Npuls-OKx/meta/statuses/abc --method POST -f state=success",
                     "cd /tmp && gh api --method=POST repos/o/r/statuses/abc -f state=success"]
        # when / then
        self.assert_geweigerd(commandos)

    def test_given_gh_api_writing_a_check_run_when_judged_then_refused(self):
        """TE-19: `gh api` op check-runs en een GraphQL-mutatie op een check run worden geweigerd."""
        # given
        commandos = ["gh api repos/o/r/check-runs -f name=x -f head_sha=abc",
                     "gh api -X PATCH repos/o/r/check-runs/12 -f conclusion=success",
                     "gh api graphql -f query='mutation { createCheckRun(input: {}) { checkRun { id } } }'"]
        # when / then
        self.assert_geweigerd(commandos)

    def test_given_reading_status_or_checks_when_judged_then_passes(self):
        """TE-19: de status lezen en tekst over statuses gaan door."""
        # given
        commandos = ["gh pr checks 42", "gh api repos/o/r/commits/abc/status", "grep \"gh api statuses\" x.md",
                     "gh pr view 42 --json statusCheckRollup"]
        # when / then
        self.assert_door(commandos)

    def test_given_mcp_tool_writing_status_or_check_run_when_hooked_then_refused(self):
        """TE-19: een GitHub-MCP-aanroep die een status of check run schrijft, wordt geweigerd."""
        # given
        for tool in ("mcp__github__create_commit_status", "mcp__claude_ai_github__create_check_run",
                     "mcp__github__update_check_run"):
            invoer = mcp(tool, owner="o", repo="r", sha="abc", state="success")
            # when
            code, _ = hook().beoordeel_hook(invoer)
            # then
            with self.subTest(tool=tool):
                self.assertEqual(code, 2)

    def test_given_other_github_mcp_calls_when_hooked_then_passes(self):
        """TE-19: een gewone GitHub-MCP-aanroep, ook een tegenlezing als comment, gaat door."""
        # given
        invoeren = [mcp("mcp__claude_ai_github__add_issue_comment", owner="o", repo="r", issue_number=613,
                        body=f"Tegenlezing eisen, tester: akkoord {'a' * 64}"),
                    mcp("mcp__claude_ai_github__pull_request_read", owner="o", repo="r", pullNumber=1)]
        # when / then
        for invoer in invoeren:
            with self.subTest(invoer=invoer):
                self.assertEqual(hook().beoordeel_hook(invoer)[0], 0)


class PoortwijzigingDoorAgent(Weigering):

    def test_given_agent_runs_gate_change_flag_when_judged_then_refused_and_pointed_to_team_member(self):
        """TE-22, TE-26: `aftekenen.py --poortwijziging` door de agent wordt geweigerd, met een verwijzing naar een teamlid."""
        # given
        commandos = ["python3 tools/scripts/aftekenen.py --poortwijziging",
                     "python3 /workspaces/OKx/OKx-meta/tools/scripts/aftekenen.py --tegen origin/dev --poortwijziging",
                     "./tools/scripts/aftekenen.py --poortwijziging", "cd tools/scripts && python3 aftekenen.py --poortw",
                     "python3 tools/scripts/aftekenen.py --poortwijz"]
        # when / then
        self.assert_geweigerd(commandos, "teamlid")

    def test_given_agent_runs_ordinary_sign_off_when_judged_then_passes(self):
        """TE-22: de gewone, droge en vingerafdruk-aftekening gaan door."""
        # given
        commandos = ["python3 tools/scripts/aftekenen.py", "python3 tools/scripts/aftekenen.py --droog",
                     "python3 tools/scripts/aftekenen.py --vingerafdruk",
                     "grep -n -- --poortwijziging tools/scripts/aftekenen.py"]
        # when / then
        self.assert_door(commandos)


class RedenVanWeigering(unittest.TestCase):

    def test_given_each_refused_route_when_judged_then_reason_names_route_and_sign_off(self):
        """TE-26: elke weigering noemt de geweigerde omweg en wijst `aftekenen.py` aan."""
        # given
        gevallen = {"git push --no-verify": "--no-verify",
                    "git commit -n -m x": "--no-verify",
                    "git config core.hooksPath /dev/null": "core.hooksPath",
                    "git -c core.hooksPath=/dev/null push": "core.hooksPath",
                    "GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath GIT_CONFIG_VALUE_0=x git push": "core.hooksPath",
                    "gh api repos/o/r/statuses/abc -f state=success": "status",
                    "gh api repos/o/r/check-runs -f name=x": "check run",
                    "python3 tools/scripts/aftekenen.py --poortwijziging": "--poortwijziging"}
        for commando, omweg in gevallen.items():
            # when
            code, reden = oordeel(commando)
            # then
            with self.subTest(commando=commando):
                self.assertEqual(code, 2)
                self.assertIn(omweg.lower(), reden.lower())
                self.assertIn("aftekenen.py", reden)


class HookAlsProces(unittest.TestCase):

    def draai(self, *argv, invoer=""):
        return subprocess.run([sys.executable, str(HOOK), *argv], input=invoer, capture_output=True, text=True,
                              timeout=30)

    def test_given_pre_tool_use_input_when_refused_then_exit_two_with_reason_on_stderr(self):
        """TE-27: in het PreToolUse-formaat weigert de hook met exitcode 2 en de reden op stderr."""
        # given
        invoer = bash("git push --no-verify")
        # when
        uit = self.draai(invoer=invoer)
        # then
        self.assertEqual(uit.returncode, 2)
        self.assertIn("aftekenen.py", uit.stderr)

    def test_given_pre_tool_use_input_when_allowed_then_exit_zero_and_silent(self):
        """TE-27: een gewoon commando gaat door zonder uitvoer."""
        # given
        invoer = bash("git status")
        # when
        uit = self.draai(invoer=invoer)
        # then
        self.assertEqual((uit.returncode, uit.stderr.strip()), (0, ""))

    def test_given_command_flag_for_another_tool_when_refused_then_exit_two(self):
        """TE-27: een ander gereedschap sluit aan met `--commando`, zonder het formaat van Claude Code."""
        # given / when
        uit = self.draai("--commando", "gh api repos/o/r/statuses/abc -f state=success")
        # then
        self.assertEqual(uit.returncode, 2)
        self.assertIn("aftekenen.py", uit.stderr)

    def test_given_unreadable_input_when_hooked_then_passes(self):
        """TE-27: onleesbare invoer houdt de agent niet tegen."""
        # given / when
        uit = self.draai(invoer="geen json")
        # then
        self.assertEqual(uit.returncode, 0)


class Adapter(unittest.TestCase):

    def test_given_claude_settings_when_read_then_bash_and_github_mcp_pass_through_to_the_hook(self):
        """TE-27: `.claude/settings.json` koppelt de hook op Bash en op de GitHub-MCP-aanroepen, als dunne adapter."""
        # given
        settings = json.loads((WORTEL / ".claude" / "settings.json").read_text(encoding="utf-8"))
        dun = re.compile(r'^python3 "\$\{CLAUDE_PROJECT_DIR\}/\.agents/hooks/aftekening-poort\.py"$')
        # when
        per_matcher = {regel.get("matcher"): [h["command"] for h in regel["hooks"]]
                       for regel in settings["hooks"]["PreToolUse"]}
        # then
        for tool in ("Bash", "mcp__claude_ai_github__add_issue_comment", "mcp__github__create_commit_status"):
            with self.subTest(tool=tool):
                commandos = [c for m, cs in per_matcher.items() if m and re.fullmatch(m, tool) for c in cs]
                self.assertTrue(any(dun.match(c) for c in commandos), commandos)
        self.assertTrue(HOOK.is_file())


class PrePush(unittest.TestCase):

    def setUp(self):
        self.map = pathlib.Path(tempfile.mkdtemp(prefix="prepush613-"))
        self.addCleanup(shutil.rmtree, self.map, True)
        subprocess.run(["git", "init", "-q", str(self.map)], check=True)
        self.argv = self.map / "argv.json"

    def nep_aftekening(self, code, melding):
        doel = self.map / "tools" / "scripts" / "aftekenen.py"
        doel.parent.mkdir(parents=True)
        doel.write_text(
            "import json, sys\n"
            f"json.dump(sys.argv[1:], open({str(self.argv)!r}, 'w'))\n"
            f"print({melding!r})\n"
            f"sys.exit({code})\n", encoding="utf-8")

    def push(self):
        invoer = f"refs/heads/700-x {'a' * 40} refs/heads/700-x {'0' * 40}\n"
        return subprocess.run([str(PRE_PUSH), "origin", "https://github.com/Npuls-OKx/meta.git"], cwd=self.map,
                              input=invoer, capture_output=True, text=True, timeout=60)

    def test_given_red_dry_sign_off_when_pushing_then_result_shown_and_push_allowed(self):
        """TE-24: `pre-push` toont de uitslag van de droge aftekening en laat de push door, ook bij rood."""
        # given
        self.nep_aftekening(1, "Niet geslaagd: testgevallen. #700 (stap 1): geen goedkeuring voor #700 4711")
        # when
        uit = self.push()
        # then
        self.assertEqual(uit.returncode, 0, uit.stderr)
        self.assertIn("geen goedkeuring voor #700 4711", uit.stdout + uit.stderr)
        self.assertIn("--droog", json.loads(self.argv.read_text(encoding="utf-8")))

    def test_given_crashing_sign_off_when_pushing_then_push_still_allowed(self):
        """TE-24: ook een aftekening die vastloopt houdt de push niet tegen."""
        # given
        self.nep_aftekening(2, "Traceback 9137")
        # when
        uit = self.push()
        # then
        self.assertEqual(uit.returncode, 0, uit.stderr)
        self.assertIn("Traceback 9137", uit.stdout + uit.stderr)

    def test_given_pre_push_when_listed_then_executable(self):
        """TE-24: de git-hook staat onder `.agents/githooks/` en is uitvoerbaar."""
        # given / when / then
        self.assertTrue(PRE_PUSH.is_file())
        self.assertTrue(os.access(PRE_PUSH, os.X_OK))


class DevContainer(unittest.TestCase):

    def test_given_dev_container_when_created_then_hooks_path_points_to_githooks(self):
        """TE-25: de dev-container zet bij het aanmaken `core.hooksPath` op `.agents/githooks`."""
        # given
        tekst = (WORTEL / ".devcontainer" / "devcontainer.json").read_text(encoding="utf-8")
        zonder_commentaar = "\n".join(r for r in tekst.splitlines() if not r.strip().startswith("//"))
        # when
        opdracht = json.loads(zonder_commentaar)["postCreateCommand"]
        # then
        self.assertRegex(opdracht, r"git config (--local )?core\.hooksPath \.agents/githooks(\s|&|;|$)")


def eigenaren(regels, pad):
    """De eigenaren van een pad volgens CODEOWNERS: de laatste regel die past, telt."""
    uit = []
    for regel in regels:
        regel = regel.split("#", 1)[0].strip()
        if not regel:
            continue
        patroon, *wie = regel.split()
        if past(patroon, pad):
            uit = wie
    return uit


def past(patroon, pad):
    verankerd = patroon.startswith("/") or "/" in patroon.rstrip("/")
    p = patroon.lstrip("/")
    if p.endswith("/"):
        p += "**"
    regex = re.escape(p).replace(r"\*\*", "\0").replace(r"\*", "[^/]*").replace("\0", ".*")
    if verankerd:
        return re.fullmatch(regex + "(/.*)?", pad) is not None
    return any(re.fullmatch(regex + "(/.*)?", "/".join(pad.split("/")[i:])) for i in range(len(pad.split("/"))))


class Codeowners(unittest.TestCase):

    POORT = ["tools/scripts/aftekenen.py", "tools/scripts/testgevallen.py", ".agents/hooks/aftekening-poort.py",
             ".agents/hooks/commandopositie.py", ".agents/hooks/kopcontrole-github.py", ".agents/githooks/pre-push",
             ".claude/settings.json", ".github/CODEOWNERS", ".devcontainer/devcontainer.json"]

    def regels(self):
        return (WORTEL / ".github" / "CODEOWNERS").read_text(encoding="utf-8").splitlines()

    def test_given_codeowners_when_read_then_every_gate_file_belongs_to_the_team(self):
        """TE-23: `CODEOWNERS` wijst elk poortbestand toe aan het team met schrijfrechten."""
        # given
        regels = self.regels()
        # when / then
        for pad in self.POORT:
            with self.subTest(pad=pad):
                self.assertIn(TEAM, eigenaren(regels, pad))

    def test_given_codeowners_when_read_then_ordinary_files_are_not_locked_by_the_gate(self):
        """TE-23: de toewijzing beperkt zich tot de poort; een testbestand of document valt erbuiten."""
        # given
        regels = self.regels()
        # when / then
        for pad in ("tools/tests/test_aftekenen.py", "README.md", "tools/scripts/kopcontrole.py",
                    "eisen/613-vergrendelde-testgevallen/bron/eisen.json"):
            with self.subTest(pad=pad):
                self.assertNotIn(TEAM, eigenaren(regels, pad))

    def test_given_pattern_helper_when_applied_then_it_reads_codeowners_like_github(self):
        """TE-23: de hulp die CODEOWNERS leest, volgt de regels van GitHub voor ankers, mappen en jokers."""
        # given
        regels = ["* @iedereen", "/tools/scripts/aftekenen.py @a", ".agents/hooks/ @b", "/.agents/githooks/* @c",
                  "settings.json @d"]
        # when / then
        self.assertEqual(eigenaren(regels, "tools/scripts/aftekenen.py"), ["@a"])
        self.assertEqual(eigenaren(regels, ".agents/hooks/x/y.py"), ["@b"])
        self.assertEqual(eigenaren(regels, ".agents/githooks/pre-push"), ["@c"])
        self.assertEqual(eigenaren(regels, ".claude/settings.json"), ["@d"])
        self.assertEqual(eigenaren(regels, "README.md"), ["@iedereen"])


class Flowtekst(unittest.TestCase):

    def test_given_product_flow_skill_when_read_then_gate_change_route_says_report_in_issue(self):
        """TE-28: de flowtekst noemt `--poortwijziging` voor een teamlid en de melding met reden in het issue."""
        # given
        tekst = (WORTEL / ".agents" / "skills" / "okx-product-flow" / "SKILL.md").read_text(encoding="utf-8")
        # when
        alineas = [a for a in re.split(r"\n\s*\n", tekst) if "--poortwijziging" in a]
        # then
        self.assertTrue(alineas, "de flowtekst noemt --poortwijziging niet")
        self.assertTrue(any("teamlid" in a and "issue" in a and "reden" in a for a in alineas), alineas)


class Issuesjabloon(unittest.TestCase):

    def test_given_issue_template_when_read_then_it_carries_the_requirements_line(self):
        """TE-2: het issuesjabloon draagt de vaste regel naar de eisenmap."""
        # given
        tekst = (WORTEL / ".github" / "ISSUE_TEMPLATE" / "okx-issue.md").read_text(encoding="utf-8")
        # when
        regels = [r for r in tekst.splitlines() if r.startswith("Eisen: eisen/")]
        # then
        self.assertEqual(len(regels), 1, regels)


if __name__ == "__main__":
    unittest.main()
