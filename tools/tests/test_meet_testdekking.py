"""Testgevallen voor tools/scripts/meet_testdekking.py (issue #613, nulmeting en nameting).

Het script meet een opgegeven reeks gemergde pull requests: per pull request de gesloten issues,
het aantal criteria, het aantal criteria met een testgeval en het aantal reviewbevindingen dat
een testgeval had kunnen vangen. Wat niet uit GitHub volgt, komt uit een bronbestand met
oordelen; het script telt en oordeelt niet.

Interface die deze tests vastleggen:
  criteria_in(issuetekst) -> int
  meet_pr(nummer, oordelen, run=...) -> dict met pr, issues, criteria, met_testgeval, vangbaar
  main(argv, run=..., schrijf=...) -> int          --pr N (herhaalbaar), --oordelen <pad>
  bronbestand: eisen/613-vergrendelde-testgevallen/bron/meting.json
    {"pull_requests": [{"pr": int, "rol": str, "criteria_met_testgeval": {"<issue>": [int, ...]},
                        "bevindingen": [{"link": "https://...", "vangbaar": bool}]}]}
"""

import importlib.util
import json
import pathlib
import shutil
import tempfile
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
SCRIPT = WORTEL / "tools" / "scripts" / "meet_testdekking.py"
METING = WORTEL / "eisen" / "613-vergrendelde-testgevallen" / "bron" / "meting.json"
_MODULE = None


def md():
    global _MODULE
    if _MODULE is None:
        spec = importlib.util.spec_from_file_location("meet_testdekking_613", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _MODULE = module
    return _MODULE


def issuetekst(aantal, eisenregel=""):
    criteria = "\n".join(f"{i}. **Criterium {i}.** Tekst.\n   Gegeven x, wanneer y, dan z." for i in range(1, aantal + 1))
    return (f"## Story\n\nAls x wil ik y.\n\n{eisenregel}\n\n## Aanleiding\n\n1. Geen criterium.\n2. Ook niet.\n\n"
            f"## Acceptatiecriteria\n\n{criteria}\n\n## Restrisico\n\n1. Geen criterium.\n")


class NepGitHub:
    """Antwoordt op gh en `git show` met vaste stukken; er gaat niets over het netwerk."""

    def __init__(self, prs, issues, bestanden=None):
        self.prs, self.issues, self.bestanden = prs, issues, bestanden or {}

    def __call__(self, cmd, cwd=None):
        cmd = [str(c) for c in cmd]
        if cmd[:2] == ["git", "show"]:
            sleutel = cmd[2]
            return (0, self.bestanden[sleutel]) if sleutel in self.bestanden else (128, f"fatal: path {sleutel}")
        if cmd[0] != "gh":
            return 1, f"onverwacht commando: {cmd}"
        if "pr" in cmd and "view" in cmd:
            nummer = int(next(c for c in cmd[cmd.index("view") + 1:] if c.isdigit()))
            sluit = [{"number": n} for n in self.prs[nummer]]
            return 0, json.dumps({"number": nummer, "closingIssuesReferences": sluit,
                                  "mergeCommit": {"oid": f"{nummer:040d}"}, "state": "MERGED"})
        if "issue" in cmd and "view" in cmd:
            nummer = int(next(c for c in cmd[cmd.index("view") + 1:] if c.isdigit()))
            body = self.issues[nummer]
            return 0, body if any(c in ("-q", "--jq") for c in cmd) else json.dumps({"number": nummer, "body": body})
        return 1, f"onverwacht gh-commando: {cmd}"


def oordeel(pr, criteria=None, vangbaar=(), rol="tester"):
    return {"pr": pr, "rol": rol, "criteria_met_testgeval": criteria or {},
            "bevindingen": [{"link": f"https://github.com/Npuls-OKx/meta/pull/{pr}#discussion_r{i}", "vangbaar": v}
                            for i, v in enumerate(vangbaar)]}


class CriteriaTellen(unittest.TestCase):

    def test_given_numbered_criteria_under_the_heading_when_counted_then_only_those(self):
        """TE-37: alleen de genummerde punten onder de kop Acceptatiecriteria tellen als criterium."""
        # given / when / then
        for aantal in (1, 3, 7):
            with self.subTest(aantal=aantal):
                self.assertEqual(md().criteria_in(issuetekst(aantal)), aantal)

    def test_given_issue_without_criteria_heading_when_counted_then_zero(self):
        """TE-37: een issue zonder kop Acceptatiecriteria heeft nul criteria."""
        # given
        tekst = "## Story\n\n1. Een lijst.\n2. Nog een.\n"
        # when / then
        self.assertEqual(md().criteria_in(tekst), 0)


class MetenVoorDePoort(unittest.TestCase):

    def test_given_pull_request_before_the_gate_when_measured_then_counts_from_issue_and_judgement(self):
        """TE-37, TE-38: voor de poort komen de criteria uit het issue en het oordeel uit het bronbestand."""
        # given
        gh = NepGitHub(prs={601: [590]}, issues={590: issuetekst(3)})
        oordelen = {"pull_requests": [oordeel(601, {"590": [1, 3]}, vangbaar=(True, False, True))]}
        # when
        rij = md().meet_pr(601, oordelen, run=gh)
        # then
        self.assertEqual((rij["pr"], rij["issues"], rij["criteria"], rij["met_testgeval"], rij["vangbaar"]),
                         (601, [590], 3, 2, 2))

    def test_given_pull_request_closing_two_issues_when_measured_then_counts_add_up(self):
        """TE-37: een pull request die twee issues sluit, telt de criteria van beide."""
        # given
        gh = NepGitHub(prs={605: [591, 592]}, issues={591: issuetekst(2), 592: issuetekst(5)})
        oordelen = {"pull_requests": [oordeel(605, {"591": [2], "592": [1, 2, 4]}, vangbaar=(False,))]}
        # when
        rij = md().meet_pr(605, oordelen, run=gh)
        # then
        self.assertEqual((rij["issues"], rij["criteria"], rij["met_testgeval"], rij["vangbaar"]),
                         ([591, 592], 7, 4, 0))


class MetenOnderDePoort(unittest.TestCase):

    def test_given_pull_request_under_the_gate_when_measured_then_coverage_comes_from_the_chain(self):
        """TE-38: onder de poort leest het script de keten uit het eisenbestand in de merge-commit."""
        # given
        oid = f"{720:040d}"
        eisen = {
            "criteria": [{"id": "AC-1", "tekst": "a"}, {"id": "AC-2", "tekst": "b"}, {"id": "AC-3", "tekst": "c"}],
            "eisen": [
                {"id": "BE-1", "laag": "business", "moscow": "Must", "tekst": "x", "herleid": ["AC-1"], "maker": "a"},
                {"id": "BE-2", "laag": "business", "moscow": "Must", "tekst": "x", "herleid": ["AC-2"], "maker": "a"},
                {"id": "BE-3", "laag": "business", "moscow": "Must", "tekst": "x", "herleid": ["AC-3"], "maker": "a"},
                {"id": "FE-1", "laag": "functioneel", "tekst": "x", "herleid": ["BE-1"], "maker": "b"},
                {"id": "FE-2", "laag": "functioneel", "tekst": "x", "herleid": ["BE-2", "BE-3"], "maker": "b"},
                {"id": "TE-1", "laag": "technisch", "tekst": "x", "herleid": ["FE-1"], "maker": "c"},
                {"id": "TE-2", "laag": "technisch", "tekst": "x", "herleid": ["FE-2"], "maker": "c"},
            ],
            "testgevallen": [{"bestand": "tools/tests/test_x720.py", "maker": "c"}],
        }
        test = ('import unittest\n\nclass K(unittest.TestCase):\n    def test_a(self):\n        """TE-2: a."""\n')
        gh = NepGitHub(prs={720: [710]}, issues={710: issuetekst(9, "Eisen: eisen/710-x/")},
                       bestanden={f"{oid}:eisen/710-x/bron/eisen.json": json.dumps(eisen),
                                  f"{oid}:tools/tests/test_x720.py": test})
        oordelen = {"pull_requests": [oordeel(720, vangbaar=(True,))]}
        # when
        rij = md().meet_pr(720, oordelen, run=gh)
        # then
        self.assertEqual((rij["criteria"], rij["met_testgeval"], rij["vangbaar"]), (3, 2, 1))


class Uitvoer(unittest.TestCase):

    def setUp(self):
        self.map = pathlib.Path(tempfile.mkdtemp(prefix="meet613-"))
        self.addCleanup(shutil.rmtree, self.map, True)

    def draai(self, argv, gh):
        regels = []
        try:
            code = md().main(argv, run=gh, schrijf=regels.append)
        except SystemExit as stop:
            code = stop.code if isinstance(stop.code, int) else 1
        return code, "\n".join(str(r) for r in regels)

    def test_given_series_of_pull_requests_when_measured_then_markdown_table_row_per_pull_request(self):
        """TE-37: het script levert een tabel met een rij per pull request, aandeel als `<met>/<criteria>`."""
        # given
        gh = NepGitHub(prs={601: [590], 603: [593]}, issues={590: issuetekst(3), 593: issuetekst(4)})
        pad = self.map / "meting.json"
        pad.write_text(json.dumps({"pull_requests": [oordeel(601, {"590": [1, 3]}, vangbaar=(True, False, True)),
                                                     oordeel(603, {"593": []}, vangbaar=())]}), encoding="utf-8")
        # when
        code, uit = self.draai(["--pr", "601", "--pr", "603", "--oordelen", str(pad)], gh)
        # then
        self.assertEqual(code, 0, uit)
        rijen = {}
        for regel in uit.splitlines():
            cellen = [c.strip() for c in regel.strip().strip("|").split("|")]
            for c in cellen:
                if c in ("#601", "#603"):
                    rijen[c] = cellen
        self.assertEqual(sorted(rijen), ["#601", "#603"])
        self.assertIn("2/3", rijen["#601"])
        self.assertIn("2", rijen["#601"])
        self.assertIn("0/4", rijen["#603"])
        self.assertIn("0", rijen["#603"])

    def test_given_pull_request_before_the_gate_without_judgement_when_measured_then_exit_one_naming_it(self):
        """TE-38: ontbreekt het oordeel voor een pull request voor de poort, dan telt het script niet en noemt het die."""
        # given
        gh = NepGitHub(prs={601: [590], 604: [594]}, issues={590: issuetekst(3), 594: issuetekst(2)})
        pad = self.map / "meting.json"
        pad.write_text(json.dumps({"pull_requests": [oordeel(601, {"590": [1]})]}), encoding="utf-8")
        # when
        code, uit = self.draai(["--pr", "601", "--pr", "604", "--oordelen", str(pad)], gh)
        # then
        self.assertEqual(code, 1)
        self.assertIn("#604", uit)

    def test_given_judgement_without_role_when_measured_then_exit_one(self):
        """TE-38: een oordeel zonder de rol van de beoordelaar telt niet."""
        # given
        gh = NepGitHub(prs={601: [590]}, issues={590: issuetekst(3)})
        pad = self.map / "meting.json"
        pad.write_text(json.dumps({"pull_requests": [oordeel(601, {"590": [1]}, rol="")]}), encoding="utf-8")
        # when
        code, uit = self.draai(["--pr", "601", "--oordelen", str(pad)], gh)
        # then
        self.assertEqual(code, 1)
        self.assertIn("#601", uit)


class Bronbestand(unittest.TestCase):

    def test_given_judgement_file_of_613_when_read_then_every_entry_is_complete(self):
        """TE-38: het bronbestand met oordelen staat in de eisenmap van #613, met per pull request rol en bevindingen."""
        # given
        data = json.loads(METING.read_text(encoding="utf-8"))
        # when
        items = data["pull_requests"]
        # then
        self.assertTrue(items)
        for item in items:
            with self.subTest(pr=item.get("pr")):
                self.assertIsInstance(item["pr"], int)
                self.assertTrue(str(item["rol"]).strip())
                self.assertIsInstance(item["criteria_met_testgeval"], dict)
                for bevinding in item["bevindingen"]:
                    self.assertTrue(bevinding["link"].startswith("https://github.com/"))
                    self.assertIsInstance(bevinding["vangbaar"], bool)


if __name__ == "__main__":
    unittest.main()
