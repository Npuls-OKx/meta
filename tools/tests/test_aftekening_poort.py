"""Testgevallen voor de poort rond de aftekening (issue #613, criteria 4 en 5).

Een agent kan de aftekening niet omzeilen: de hook .agents/hooks/aftekening-poort.py weigert de
commando's waarmee een agent de controle overslaat, zelf een status zet of zelf zijn
testgevallen goedkeurt. De git-hook .agents/githooks/pre-push laat bij elke push de uitslag
zien en houdt de push niet tegen; de poort is de status `lokale-aftekening`. Daarnaast toetst
dit bestand of de adapters en de flowteksten naar de poort wijzen.
"""

import json
import os
import pathlib
import stat
import subprocess
import sys
import tempfile
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
HOOK = WORTEL / ".agents" / "hooks" / "aftekening-poort.py"
PRE_PUSH = WORTEL / ".agents" / "githooks" / "pre-push"
GOEDKEURING = "Testgevallen goedgekeurd: " + "a" * 64


def hook(invoer: dict) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HOOK)], input=json.dumps(invoer), capture_output=True, text=True)


def bash(commando: str, cwd: pathlib.Path = WORTEL) -> dict:
    return {"tool_name": "Bash", "tool_input": {"command": commando}, "cwd": str(cwd)}


class Fixture(unittest.TestCase):

    def setUp(self):
        self.map = pathlib.Path(tempfile.mkdtemp())
        (self.map / "goed.md").write_text(f"## Akkoord\n\n{GOEDKEURING}\n", encoding="utf-8")
        (self.map / "gewoon.md").write_text("## Voortgang\n\nStap 2 is klaar.\n", encoding="utf-8")

    def assertGeweigerd(self, invoer):
        uit = hook(invoer)
        self.assertEqual(uit.returncode, 2, uit.stderr)
        self.assertIn("aftekening", uit.stderr.lower())

    def assertDoorgelaten(self, invoer):
        uit = hook(invoer)
        self.assertEqual(uit.returncode, 0, uit.stderr)


class ControleOverslaan(Fixture):

    def test_given_push_with_no_verify_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("git push --no-verify origin 613-x"))

    def test_given_push_with_abbreviated_no_verify_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("git push --no-v origin 613-x"))

    def test_given_commit_with_no_verify_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("git commit --no-verify -m x"))

    def test_given_commit_with_short_n_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("git commit -n -m x"))

    def test_given_hooks_path_override_on_command_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("git -c core.hooksPath=/dev/null push"))

    def test_given_hooks_path_config_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("git config core.hooksPath /dev/null"))

    def test_given_git_config_environment_variable_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.hooksPath git push"))

    def test_given_dry_run_push_when_hooked_then_allowed(self):
        # given / when / then
        self.assertDoorgelaten(bash("git push -n origin 613-x"))

    def test_given_plain_push_when_hooked_then_allowed(self):
        # given / when / then
        self.assertDoorgelaten(bash("git push -u origin 613-x"))

    def test_given_other_git_config_when_hooked_then_allowed(self):
        # given / when / then
        self.assertDoorgelaten(bash("git config user.name teamlid"))

    def test_given_text_mentioning_no_verify_when_hooked_then_allowed(self):
        # given / when / then
        self.assertDoorgelaten(bash('echo "git push --no-verify" && grep -r "gh api statuses" .'))


class StatusZelfZetten(Fixture):

    def test_given_status_api_call_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("gh api repos/x/y/statuses/abc -f state=success"))

    def test_given_quoted_status_path_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("gh api 'repos/o/r/statuses/x' -f state=success"))

    def test_given_check_runs_api_call_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("gh api repos/o/r/check-runs -f name=lokale-aftekening"))

    def test_given_gate_change_signoff_by_agent_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("python3 tools/scripts/aftekenen.py --poortwijziging"))

    def test_given_regular_signoff_when_hooked_then_allowed(self):
        # given / when / then
        self.assertDoorgelaten(bash("python3 tools/scripts/aftekenen.py"))

    def test_given_fingerprint_when_hooked_then_allowed(self):
        # given / when / then
        self.assertDoorgelaten(bash("python3 tools/scripts/aftekenen.py --vingerafdruk"))


class ZelfGoedkeuren(Fixture):

    def test_given_comment_file_with_approval_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("gh issue comment 1 --body-file goed.md", self.map))

    def test_given_comment_file_without_approval_when_hooked_then_allowed(self):
        # given / when / then
        self.assertDoorgelaten(bash("gh issue comment 1 --body-file gewoon.md", self.map))

    def test_given_inline_body_with_approval_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash(f"gh issue comment 1 --body '{GOEDKEURING}'"))

    def test_given_api_comment_with_approval_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash(f"gh api repos/o/r/issues/613/comments -f body='{GOEDKEURING}'"))

    def test_given_issue_edit_with_approval_when_hooked_then_refused(self):
        # given / when / then
        self.assertGeweigerd(bash("gh issue edit 1 --body-file goed.md", self.map))

    def test_given_mcp_comment_with_approval_when_hooked_then_refused(self):
        # given
        invoer = {"tool_name": "mcp__claude_ai_github__add_issue_comment",
                  "tool_input": {"owner": "o", "repo": "r", "issue_number": 1, "body": GOEDKEURING}}
        # when / then
        self.assertGeweigerd(invoer)

    def test_given_mcp_comment_without_approval_when_hooked_then_allowed(self):
        # given
        invoer = {"tool_name": "mcp__claude_ai_github__add_issue_comment",
                  "tool_input": {"owner": "o", "repo": "r", "issue_number": 1, "body": "Stap 2 is klaar."}}
        # when / then
        self.assertDoorgelaten(invoer)


class PrePush(unittest.TestCase):

    def test_given_hook_file_when_listed_then_executable(self):
        # given / when
        modus = PRE_PUSH.stat().st_mode
        # then
        self.assertTrue(modus & stat.S_IXUSR)

    def test_given_branch_without_approval_when_pushed_then_push_passes_with_message(self):
        # given: een aftekening die faalt op een ontbrekende goedkeuring
        map_ = pathlib.Path(tempfile.mkdtemp())
        nep = map_ / "nep_aftekenen.py"
        nep.write_text("print('#700: geen goedkeuring voor #700')\nraise SystemExit(1)\n", encoding="utf-8")
        omgeving = dict(os.environ, AFTEKENEN_SCRIPT=str(nep))
        # when
        uit = subprocess.run([sys.executable, str(PRE_PUSH)], input="", capture_output=True, text=True,
                             env=omgeving, cwd=WORTEL)
        # then
        self.assertEqual(uit.returncode, 0)
        self.assertIn("geen goedkeuring voor #700", uit.stdout + uit.stderr)


class Adapters(unittest.TestCase):

    def test_given_claude_settings_when_read_then_hook_on_bash_and_github_tools(self):
        # given
        instellingen = json.loads((WORTEL / ".claude" / "settings.json").read_text(encoding="utf-8"))
        # when
        gekoppeld = {
            blok["matcher"] for blok in instellingen["hooks"]["PreToolUse"]
            if any("aftekening-poort.py" in h["command"] for h in blok["hooks"])
        }
        # then
        self.assertIn("Bash", gekoppeld)
        self.assertTrue(any("github" in m for m in gekoppeld))

    def test_given_devcontainer_when_read_then_hooks_path_set_after_create(self):
        # given
        tekst = (WORTEL / ".devcontainer" / "devcontainer.json").read_text(encoding="utf-8")
        # when / then
        self.assertIn("core.hooksPath .agents/githooks", tekst)

    def test_given_codeowners_when_read_then_every_gate_path_has_an_owner(self):
        # given
        regels = (WORTEL / ".github" / "CODEOWNERS").read_text(encoding="utf-8").splitlines()
        paden = ["/tools/scripts/aftekenen.py", "/tools/scripts/testgevallen.py", "/.agents/hooks/",
                 "/.agents/githooks/", "/.claude/settings.json", "/.github/CODEOWNERS",
                 "/.devcontainer/devcontainer.json"]
        # when
        zonder = [p for p in paden
                  if not any(r.split()[:1] == [p] and any(w.startswith("@") for w in r.split()[1:]) for r in regels)]
        # then
        self.assertEqual(zonder, [])


class Flowteksten(unittest.TestCase):
    """Criterium 5, het deel dat een script kan toetsen."""

    def test_given_product_flow_rule_when_read_then_names_line_fingerprint_and_signoff(self):
        # given
        tekst = (WORTEL / ".agents" / "rules" / "product-flow.md").read_text(encoding="utf-8")
        # when / then
        for woord in ("Testgevallen:", "vingerafdruk", "aftekenen.py"):
            self.assertIn(woord, tekst)

    def test_given_product_flow_skill_when_read_then_step_1_delivers_red_tests_and_fingerprint(self):
        # given
        tekst = (WORTEL / ".agents" / "skills" / "okx-product-flow" / "SKILL.md").read_text(encoding="utf-8")
        # when / then
        for woord in ("Testgevallen:", "vingerafdruk", "rood", "--poortwijziging"):
            self.assertIn(woord, tekst)

    def test_given_controls_section_when_read_then_row_for_testgevallen(self):
        # given
        tekst = (WORTEL / ".agents" / "README.md").read_text(encoding="utf-8")
        # when / then
        self.assertIn("| Testgevallen |", tekst)

    def test_given_issue_template_when_read_then_line_for_testgevallen(self):
        # given
        tekst = (WORTEL / ".github" / "ISSUE_TEMPLATE" / "okx-issue.md").read_text(encoding="utf-8")
        # when / then
        self.assertIn("Testgevallen:", tekst)


if __name__ == "__main__":
    unittest.main()
