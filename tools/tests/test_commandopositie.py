"""Testgevallen voor .agents/hooks/commandopositie.py (issue #602).

De module beslist voor twee hooks wat een commando is en wat tekst. Een fout hier laat de
installatie-guard en de kopcontrole tegelijk lekken, of laat ze allebei gewone commando's
tegenhouden.
"""

import importlib.util
import pathlib
import re
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("commandopositie", WORTEL / ".agents" / "hooks" / "commandopositie.py")
cp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cp)

GH = re.compile(r"gh\s+issue\b")


class Commandopositie(unittest.TestCase):

    def test_given_command_after_separator_when_checked_then_found(self):
        # given
        commandos = ["ls && gh issue list", "ls; gh issue list", "ls | gh issue list", "x=$(gh issue list)"]
        # when
        gevonden = [cp.op_commandopositie(c, GH) for c in commandos]
        # then
        self.assertEqual(gevonden, [True] * 4)

    def test_given_command_inside_quotes_when_checked_then_not_found(self):
        # given / when / then
        self.assertFalse(cp.op_commandopositie('grep "gh issue" bestand', GH))

    def test_given_command_inside_heredoc_when_checked_then_not_found(self):
        # given
        commando = "cat > n.md <<'EOF'\ngh issue list\nEOF"
        # when / then
        self.assertFalse(cp.op_commandopositie(commando, GH))

    def test_given_apostrophe_in_comment_when_checked_then_next_line_still_a_command(self):
        # given
        commando = "# de scenario's\ngh issue list"
        # when / then
        self.assertTrue(cp.op_commandopositie(commando, GH))

    def test_given_escaped_apostrophe_when_checked_then_rest_still_a_command(self):
        # given
        commando = "echo it\\'s && gh issue list"
        # when / then
        self.assertTrue(cp.op_commandopositie(commando, GH))

    def test_given_hash_inside_word_when_checked_then_not_a_comment(self):
        # given: een # midden in een woord opent geen commentaar
        commando = "echo a#b && gh issue list"
        # when / then
        self.assertTrue(cp.op_commandopositie(commando, GH))

    def test_given_unclosed_quote_when_checked_then_reported_as_incomplete(self):
        # given / when / then
        self.assertTrue(cp.onvolledig("echo 'open && gh issue list"))
        self.assertFalse(cp.onvolledig("echo 'dicht' && gh issue list"))


if __name__ == "__main__":
    unittest.main()
