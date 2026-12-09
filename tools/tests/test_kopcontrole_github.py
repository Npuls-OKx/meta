"""Testgevallen voor .agents/hooks/kopcontrole-github.py (issue #602, criteria 2 en 5).

De hook houdt een GitHub-tekst met een zinkop tegen voordat hij verstuurd is. Een commando dat
niet naar GitHub schrijft, gaat altijd door: een hook die gewone commando's blokkeert,
ondergraaft het werk dat hij moet beschermen.
"""

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
HOOK = WORTEL / ".agents" / "hooks" / "kopcontrole-github.py"

ZINKOP = "## Zo lees je een beeld\n\nTekst.\n"
LABEL = "## Leeswijzer\n\nDe scenario's van het team.\n"


def hook(invoer: dict | str) -> subprocess.CompletedProcess:
    tekst = invoer if isinstance(invoer, str) else json.dumps(invoer)
    return subprocess.run([sys.executable, str(HOOK)], input=tekst, capture_output=True, text=True)


def bash(commando: str, cwd: pathlib.Path) -> dict:
    return {"tool_name": "Bash", "tool_input": {"command": commando}, "cwd": str(cwd)}


class Fixture(unittest.TestCase):

    def setUp(self):
        self.map = pathlib.Path(tempfile.mkdtemp())
        (self.map / "zin.md").write_text(ZINKOP, encoding="utf-8")
        (self.map / "label.md").write_text(LABEL, encoding="utf-8")


class GhSchrijfcommando(Fixture):

    def test_given_body_file_with_sentence_heading_when_hook_runs_then_blocked_with_reason(self):
        # given
        invoer = bash("gh issue comment 12 --body-file zin.md", self.map)
        # when
        uit = hook(invoer)
        # then
        self.assertEqual(uit.returncode, 2)
        self.assertIn("zin.md:1: kop 'Zo lees je een beeld'", uit.stderr)

    def test_given_body_file_with_labels_when_hook_runs_then_passes(self):
        # given
        invoer = bash("gh issue comment 12 --body-file label.md", self.map)
        # when / then
        self.assertEqual(hook(invoer).returncode, 0)

    def test_given_each_write_subcommand_when_sentence_heading_then_blocked(self):
        # given
        commandos = ["gh issue create --title t --body-file zin.md", "gh issue edit 3 -F zin.md",
                     "gh pr create --title t --body-file zin.md", "gh pr edit 4 --body-file=zin.md",
                     "gh pr comment 4 -F zin.md", "gh pr review 4 --comment --body-file zin.md"]
        # when
        codes = [hook(bash(c, self.map)).returncode for c in commandos]
        # then
        self.assertEqual(codes, [2] * len(commandos))

    def test_given_literal_body_with_sentence_heading_when_hook_runs_then_blocked(self):
        # given
        invoer = bash("gh pr create --title t --body '## Wat ik van je nodig heb'", self.map)
        # when / then
        self.assertEqual(hook(invoer).returncode, 2)

    def test_given_relative_body_file_after_cd_when_hook_runs_then_read_from_that_directory(self):
        # given
        invoer = bash(f"cd {self.map} && gh issue create --title t --body-file zin.md", pathlib.Path("/"))
        # when / then
        self.assertEqual(hook(invoer).returncode, 2)

    def test_given_heredoc_written_file_in_same_command_when_hook_runs_then_heredoc_checked(self):
        # given: het bestand bestaat pas na het commando; de hook leest de heredoc
        commando = "cat > nieuw.md <<'EOF'\n## Hoe dit werkt\nDe scenario's\nEOF\ngh issue comment 5 --body-file nieuw.md"
        # when
        uit = hook(bash(commando, self.map))
        # then
        self.assertEqual(uit.returncode, 2)
        self.assertIn("Hoe dit werkt", uit.stderr)

    def test_given_api_body_field_when_hook_runs_then_checked(self):
        # given
        commandos = ["gh api repos/o/r/issues/1/comments -f body='## Waarom dit'",
                     "gh api repos/o/r/issues/1/comments -F body=@zin.md"]
        # when
        codes = [hook(bash(c, self.map)).returncode for c in commandos]
        # then
        self.assertEqual(codes, [2, 2])

    def test_given_api_read_when_hook_runs_then_passes(self):
        # given
        invoer = bash("gh api repos/o/r/issues/1 --jq .title", self.map)
        # when / then
        self.assertEqual(hook(invoer).returncode, 0)


class OnleesbareTekst(Fixture):

    def assertGeblokkeerdMetAdvies(self, commando):
        uit = hook(bash(commando, self.map))
        self.assertEqual(uit.returncode, 2, uit.stderr)
        self.assertIn("--body-file <pad>", uit.stderr)

    def test_given_heredoc_on_stdin_with_apostrophe_when_hook_runs_then_blocked_with_advice(self):
        # given / when / then
        self.assertGeblokkeerdMetAdvies("gh issue comment 5 --body-file - <<'EOF'\n## Leeswijzer PR's\nEOF")

    def test_given_command_substitution_when_hook_runs_then_blocked_with_advice(self):
        # given / when / then
        self.assertGeblokkeerdMetAdvies("gh pr create --title t --body \"$(cat <<'EOF'\n## Leeswijzer\nEOF\n)\"")

    def test_given_variable_body_when_hook_runs_then_blocked_with_advice(self):
        # given / when / then
        self.assertGeblokkeerdMetAdvies('gh issue comment 1 --body "$BODY"')

    def test_given_missing_body_file_when_hook_runs_then_blocked_with_advice(self):
        # given / when / then
        self.assertGeblokkeerdMetAdvies("gh issue create --title t --body-file bestaat-niet.md")


class AndereCommandos(Fixture):

    def test_given_heredoc_with_apostrophe_without_gh_when_hook_runs_then_passes(self):
        # given
        commandos = ["cat > notitie.md <<'EOF'\nDe scenario's van het team\nEOF",
                     "git commit -F - <<'EOF'\nPR's bijgewerkt\nEOF"]
        # when
        codes = [hook(bash(c, self.map)).returncode for c in commandos]
        # then
        self.assertEqual(codes, [0, 0])

    def test_given_gh_write_as_quoted_text_when_hook_runs_then_passes(self):
        # given
        invoer = bash('grep -rn "gh pr create --body-file -" .', self.map)
        # when / then
        self.assertEqual(hook(invoer).returncode, 0)

    def test_given_unreadable_input_when_hook_runs_then_passes(self):
        # given / when / then
        self.assertEqual(hook("geen json").returncode, 0)


class McpSchrijftools(unittest.TestCase):

    TOOLS = ["add_issue_comment", "issue_write", "create_pull_request", "update_pull_request",
             "update_issue_comment", "add_reply_to_pull_request_comment", "pull_request_review_write",
             "add_comment_to_pending_review"]

    def test_given_each_mcp_write_tool_with_sentence_heading_when_hook_runs_then_blocked(self):
        # given
        invoer = [{"tool_name": f"mcp__claude_ai_github__{t}", "tool_input": {"body": ZINKOP}} for t in self.TOOLS]
        # when
        codes = [hook(i).returncode for i in invoer]
        # then
        self.assertEqual(codes, [2] * len(self.TOOLS))

    def test_given_mcp_write_tool_with_labels_when_hook_runs_then_passes(self):
        # given
        invoer = {"tool_name": "mcp__github__add_issue_comment", "tool_input": {"body": LABEL}}
        # when / then
        self.assertEqual(hook(invoer).returncode, 0)

    def test_given_mcp_read_tool_when_hook_runs_then_passes(self):
        # given
        invoer = {"tool_name": "mcp__claude_ai_github__issue_read", "tool_input": {"body": ZINKOP}}
        # when / then
        self.assertEqual(hook(invoer).returncode, 0)


class ToolOnafhankelijk(Fixture):

    def test_given_command_flag_when_run_without_hook_input_then_same_decision(self):
        # given
        cmd = [sys.executable, str(HOOK), "--cwd", str(self.map), "--commando", "gh issue comment 1 --body-file zin.md"]
        # when
        uit = subprocess.run(cmd, capture_output=True, text=True)
        # then
        self.assertEqual(uit.returncode, 2)

    def test_given_settings_when_read_then_hook_is_linked_for_bash_and_mcp(self):
        # given
        settings = json.loads((WORTEL / ".claude" / "settings.json").read_text(encoding="utf-8"))
        # when
        gekoppeld = {regel["matcher"]: [h["command"] for h in regel["hooks"]] for regel in settings["hooks"]["PreToolUse"]}
        # then
        self.assertTrue(any("kopcontrole-github.py" in c for c in gekoppeld.get("Bash", [])), gekoppeld)
        mcp = [m for m in gekoppeld if m.startswith("mcp__")]
        self.assertTrue(mcp and any("kopcontrole-github.py" in c for m in mcp for c in gekoppeld[m]), gekoppeld)


if __name__ == "__main__":
    unittest.main()
