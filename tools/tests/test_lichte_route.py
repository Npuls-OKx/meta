"""Testgevallen voor de lichte en de zware route in de aftekening (issue #614).

Een issue zonder regel `Eisen:` volgt de lichte route: de poort op vergrendelde testgevallen slaat
dat issue over en meldt "lichte route". Een issue met die regel volgt de zware route uit #613.
Een regel die met `Eisen:` begint maar niet in het patroon past, of een eisenmap van het issue in de
commit zonder regel, laat de poort falen: de zware route valt niet stil weg.

De testnaam begint met de business-eis uit #614 die het testgeval toetst.
"""

import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from test_testgevallen import NepGitHub, Repo, akkoord, body, comment, draai_main, heeft_regel, poort  # noqa: E402
from test_aftekenen import NepRunner, teken  # noqa: E402


class LichteRoute(unittest.TestCase):

    def test_be1_given_issue_without_requirements_line_or_folder_when_checked_then_passes_as_light_route(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={701: "## Story\n\nEen typefout.\n"}, comments={701: []})
        # when
        code, uit = poort(repo, gh, 701)
        # then
        self.assertEqual(code, 0, uit)
        self.assertTrue(heeft_regel(uit, "#701", "lichte route"), uit)

    def test_be1_given_light_and_heavy_issue_when_checked_then_both_pass(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body(), 701: "## Story\n\nKlein werk.\n"},
                       comments={700: akkoord(repo.hash()), 701: []})
        # when
        code, uit = poort(repo, gh, 700, 701)
        # then
        self.assertEqual(code, 0, uit)
        self.assertTrue(heeft_regel(uit, "#700", "testgevallen geslaagd"), uit)
        self.assertTrue(heeft_regel(uit, "#701", "lichte route"), uit)


class ZwareRouteBlijft(unittest.TestCase):

    def test_be2_given_requirements_line_to_missing_folder_when_checked_then_fails_at_step_one(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={701: body("eisen/701-weg/")}, comments={701: []})
        # when
        code, uit = poort(repo, gh, 701)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#701", "stap 1", "eisen/701-weg/"), uit)

    def test_be2_given_malformed_requirements_line_when_checked_then_fails_and_names_the_line(self):
        # given
        repo = Repo(self)
        for tekst in ("Eisen: geen\n", "Eisen: eisen/701 weg\n", "  Eisen:eisen/701-x/\n", "eisen: eisen/701-x/\n",
                      "**Eisen:** eisen/701-x/\n", "> Eisen: eisen/701-x/\n", "- Eisen: eisen/701-x/\n",
                      "\u200bEisen: eisen/701-x/\n", "Eisen\uff1a eisen/701-x/\n"):
            gh = NepGitHub(issues={701: f"## Story\n\n{tekst}"}, comments={701: []})
            # when
            code, uit = poort(repo, gh, 701)
            # then
            with self.subTest(tekst=tekst):
                self.assertEqual(code, 1)
                self.assertTrue(heeft_regel(uit, "#701", "stap 1", "past niet"), uit)

    def test_be2_given_folder_in_commit_and_issue_without_line_when_checked_then_fails_and_names_folder(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: "## Story\n\nRegel weggehaald.\n"}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh, 700)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1", "eisen/700-voorbeeld/"), uit)
        self.assertFalse(heeft_regel(uit, "lichte route", "geslaagd"), uit)

    def test_be2_given_light_issue_when_fingerprint_requested_then_fails(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={701: "## Story\n\nKlein werk.\n"}, comments={701: []})
        # when
        code, uit = draai_main(["--vingerafdruk", "--issue", "701", "--map", str(repo.map)], gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#701", "stap 1"), uit)


class Issuesjabloon(unittest.TestCase):

    def test_be3_given_issue_template_when_read_then_it_has_a_business_requirements_table(self):
        # given
        sjabloon = pathlib.Path(__file__).resolve().parent.parent.parent / ".github" / "ISSUE_TEMPLATE" / "okx-issue.md"
        # when
        tekst = sjabloon.read_text(encoding="utf-8")
        # then
        self.assertIn("## Business-eisen", tekst)
        self.assertIn("| ID | MoSCoW | Eis | Criterium |", tekst)


class SporenVanDeZwareRoute(unittest.TestCase):

    def test_be2_given_issue_without_line_but_approval_comments_when_checked_then_fails(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={701: "## Story\n\nRegel weggehaald.\n"}, comments={701: akkoord("a" * 64)})
        # when
        code, uit = poort(repo, gh, 701)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#701", "stap 1", "spoor van de zware route"), uit)

    def test_be2_given_issue_without_line_but_sign_off_log_when_checked_then_fails(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={701: "## Story\n\nRegel weggehaald.\n"},
                       comments={701: [comment("## Aftekening\n\nGeslaagd op abc.", 1)]})
        # when
        code, uit = poort(repo, gh, 701)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#701", "spoor van de zware route"), uit)


class ZichtbareTekst(unittest.TestCase):

    def test_be1_given_requirements_line_only_in_html_comment_when_checked_then_light_route(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={701: "## Story\n\n<!--\nEisen: eisen/701-x/\n-->\n"}, comments={701: []})
        # when
        code, uit = poort(repo, gh, 701)
        # then
        self.assertEqual(code, 0, uit)
        self.assertTrue(heeft_regel(uit, "#701", "lichte route"), uit)

    def test_be1_given_example_line_in_code_block_when_checked_then_light_route(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={701: "## Story\n\n```text\nEisen: geen\n```\n"}, comments={701: []})
        # when
        code, uit = poort(repo, gh, 701)
        # then
        self.assertEqual(code, 0, uit)

    def test_be2_given_valid_line_and_folder_when_checked_then_heavy_route_still_found(self):
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: "<!-- toelichting -->\n" + body()}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh, 700)
        # then
        self.assertEqual(code, 0, uit)
        self.assertTrue(heeft_regel(uit, "#700", "testgevallen geslaagd"), uit)


class RouteInDeStatus(unittest.TestCase):

    def beschrijving(self, runner, *argv):
        code, regels = teken(runner, *argv)
        self.assertEqual(code, 0, regels)
        [gh] = runner.status_gezet()
        return next(t for t in gh if t.startswith("description="))

    def test_be2_given_light_route_output_when_signed_off_then_status_names_light_route(self):
        # given
        runner = NepRunner(uitvoer_testgevallen="#700: lichte route, geen eisenmap")
        # when
        beschrijving = self.beschrijving(runner)
        # then
        self.assertIn("lichte route", beschrijving)

    def test_be2_given_heavy_route_output_when_signed_off_then_status_names_heavy_route(self):
        # given
        runner = NepRunner(uitvoer_testgevallen="#700: testgevallen geslaagd")
        # when
        beschrijving = self.beschrijving(runner)
        # then
        self.assertIn("zware route", beschrijving)

    def test_be1_given_light_route_output_when_dry_run_then_output_names_light_route(self):
        # given
        runner = NepRunner(uitvoer_testgevallen="#614: lichte route, geen eisenmap")
        # when
        code, regels = teken(runner, "--droog")
        # then
        self.assertEqual(code, 0, regels)
        self.assertIn("testgevallen: geslaagd (lichte route)", regels)

    def test_be2_given_unknown_output_when_signed_off_then_status_says_route_unknown(self):
        # given
        runner = NepRunner(uitvoer_testgevallen="")
        # when
        beschrijving = self.beschrijving(runner)
        # then
        self.assertIn("route onbekend", beschrijving)

    def test_be2_given_gate_change_on_light_route_when_signed_off_then_status_names_both(self):
        # given
        runner = NepRunner(uitvoer_testgevallen="#700: lichte route, geen eisenmap",
                           gewijzigd_sinds_afsplitsing="tools/scripts/testgevallen.py", login="teamlid-9137")
        # when
        beschrijving = self.beschrijving(runner, "--poortwijziging")
        # then
        self.assertIn("poortwijziging", beschrijving)
        self.assertIn("lichte route", beschrijving)


if __name__ == "__main__":
    unittest.main()
