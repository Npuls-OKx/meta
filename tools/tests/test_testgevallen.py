"""Testgevallen voor tools/scripts/testgevallen.py (issue #613): de poort op vergrendelde testgevallen.

Het script toetst per issue de koppeling naar de eisenmap, de herleidingsketen in het
eisenbestand, het akkoord op de vingerafdruk en de uitslag van de vergrendelde testbestanden.

Interface die deze tests vastleggen:
  issues_uit(branch, pr_beschrijving) -> list[int]
  eisenmap_uit(issuetekst) -> str | None
  vingerafdruk(map_, eisenmap) -> str                      sha256, 64 kleine hexadecimale tekens
  testgevallen_in(bron) -> dict["Klasse.test_x", list[id]]
  controleer_keten(eisen, testgevallen) -> list[str]       een melding per gat
  criteria_uit(issuetekst) -> list[str]                   eerste regel per criterium, zonder markdown
  beoordeel_akkoord(comments, vingerafdruk, makers, schrijvers) -> list[str]
  draai_testbestand(map_, pad, run=...) -> list[str]       via `<python> -I testgevallen.py --draai-testbestand`
  main(argv, run=..., schrijf=...) -> int
    --issue N (herhaalbaar), --map, --vingerafdruk, --tegenlezing <rol> --oordeel <oordeel>, --akkoord,
    --draai-testbestand <pad>

GitHub zit achter een ingespoten `run`: gh-commando's krijgen een nep-antwoord, al het andere
draait echt. De suite gebruikt geen netwerk.
"""

import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
SCRIPT = WORTEL / "tools" / "scripts" / "testgevallen.py"
_MODULE = None


def tg():
    """Laad de module per test, zodat een ontbrekende implementatie elk testgeval apart rood maakt."""
    global _MODULE
    if _MODULE is None:
        spec = importlib.util.spec_from_file_location("testgevallen_613", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _MODULE = module
    return _MODULE


def echt(cmd, cwd=None):
    try:
        uit = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=60)
    except FileNotFoundError:
        return 127, f"commando niet gevonden: {cmd[0]}"
    return uit.returncode, (uit.stdout + uit.stderr).strip()


class NepGitHub:
    """Antwoordt op gh als GitHub; elk ander commando draait echt.

    Comments komen in pagina's van twee, zoals de REST-API ze per pagina levert: zonder
    `--paginate` alleen de eerste pagina, met `--paginate` alle pagina's achter elkaar en met
    `--slurp` erbij als lijst van pagina's. Rechten volgen uit `rollen` (login naar role_name);
    een login die er niet in staat, heeft schrijfrechten.
    """

    PAGINA = 2

    def __init__(self, issues=None, comments=None, fout=None, rollen=None):
        self.issues = dict(issues or {})
        self.comments = dict(comments or {})
        self.fout = fout
        self.rollen = dict(rollen or {})
        self.gevraagd = []
        self.geplaatst = []

    def __call__(self, cmd, cwd=None):
        cmd = [str(c) for c in cmd]
        if cmd[0] != "gh" and not cmd[0].endswith("/gh"):
            return echt(cmd, cwd)
        self.gevraagd.append(cmd)
        if self.fout:
            return 1, self.fout
        regel = " ".join(cmd)
        m = re.search(r"collaborators/([^/\s]+)/permission", regel)
        if m:
            rol = self.rollen.get(m.group(1), "write")
            if rol == "none":
                return 1, "HTTP 404: Not Found"
            permissie = {"maintain": "write", "triage": "read"}.get(rol, rol)
            return 0, json.dumps({"permission": permissie, "role_name": rol, "user": {"login": m.group(1)}})
        if "issue" in cmd and "comment" in cmd:
            nummer = int(next(c for c in cmd[cmd.index("comment") + 1:] if c.isdigit()))
            tekst = cmd[cmd.index("--body") + 1] if "--body" in cmd else cmd[cmd.index("-b") + 1]
            self.geplaatst.append((nummer, tekst))
            return 0, f"https://github.com/Npuls-OKx/meta/issues/{nummer}#issuecomment-1"
        m = re.search(r"issues/(\d+)/comments", regel)
        if m:
            alles = self.comments.get(int(m.group(1)), [])
            paginas = [alles[i:i + self.PAGINA] for i in range(0, len(alles), self.PAGINA)] or [[]]
            if "--paginate" not in cmd:
                return 0, json.dumps(paginas[0])
            if "--slurp" in cmd:
                return 0, json.dumps(paginas)
            return 0, "".join(json.dumps(p) for p in paginas)
        if "issue" in cmd and "view" in cmd:
            nummer = next(int(c) for c in cmd[cmd.index("view") + 1:] if c.lstrip("#").isdigit())
            return self.issue(nummer, cmd)
        m = re.search(r"issues/(\d+)(?:\s|$)", regel)
        if m:
            return self.issue(int(m.group(1)), ["--json"])
        return 1, f"onbekend gh-commando in de test: {regel}"

    def issue(self, nummer, cmd):
        if nummer not in self.issues:
            return 1, f"GraphQL: Could not resolve to an issue or pull request with the number of {nummer}."
        body = self.issues[nummer]
        if any(c in ("-q", "--jq", "-t", "--template") for c in cmd):
            return 0, body
        return 0, json.dumps({"number": nummer, "title": f"Issue {nummer}", "body": body})


def comment(body, minuut, login="lezer", bewerkt=False):
    gemaakt = f"2026-12-14T10:{minuut:02d}:00Z"
    return {"body": body, "user": {"login": login}, "created_at": gemaakt,
            "updated_at": f"2026-12-14T11:{minuut:02d}:00Z" if bewerkt else gemaakt}


def akkoord(vingerafdruk, rollen=("tester", "semantiek-specialist"), begin=1):
    lezingen = [comment(f"Tegenlezing eisen, {rol}: akkoord {vingerafdruk}", begin + i, login=f"agent{i}")
                for i, rol in enumerate(rollen)]
    return lezingen + [comment(f"Testgevallen goedgekeurd: {vingerafdruk}", begin + len(rollen), login="teamlid")]


GROEN_TESTBESTAND = '''\
import unittest


class Voorbeeld(unittest.TestCase):

    def test_given_two_when_added_then_four(self):
        """TE-1: twee plus twee."""
        self.assertEqual(2 + 2, 4)


if __name__ == "__main__":
    unittest.main()
'''


def basis_eisen(bestand="tools/tests/test_voorbeeld700.py"):
    return {
        "issue": 700,
        "criteria": [{"id": "AC-1", "tekst": "Een criterium voor de poort."}],
        "eisen": [
            {"id": "BE-1", "laag": "business", "moscow": "Must", "tekst": "b", "herleid": ["AC-1"],
             "maker": "business-analist"},
            {"id": "FE-1", "laag": "functioneel", "tekst": "f", "herleid": ["BE-1"], "maker": "architect"},
            {"id": "TE-1", "laag": "technisch", "tekst": "t", "herleid": ["FE-1"], "maker": "test engineer"},
        ],
        "testgevallen": [{"bestand": bestand, "maker": "test engineer"}],
    }


class Repo:
    """Een kopie van een commit in een tijdelijke map, met een eisenmap en testbestanden."""

    def __init__(self, testcase, eisenmap="eisen/700-voorbeeld/", eisen=None, bestanden=None):
        self.map = pathlib.Path(tempfile.mkdtemp(prefix="tg613-"))
        testcase.addCleanup(shutil.rmtree, self.map, True)
        self.eisenmap = eisenmap
        self.schrijf_eisen(basis_eisen() if eisen is None else eisen)
        for pad, inhoud in (bestanden if bestanden is not None
                            else {"tools/tests/test_voorbeeld700.py": GROEN_TESTBESTAND}).items():
            self.schrijf(pad, inhoud)

    def schrijf(self, pad, inhoud, newline="\n"):
        doel = self.map / pad
        doel.parent.mkdir(parents=True, exist_ok=True)
        with open(doel, "w", encoding="utf-8", newline=newline) as f:
            f.write(inhoud)

    def schrijf_eisen(self, eisen, newline="\n"):
        self.schrijf(self.eisenmap + "bron/eisen.json", json.dumps(eisen, indent=2, ensure_ascii=False) + "\n",
                     newline=newline)

    def eisen(self):
        return json.loads((self.map / self.eisenmap / "bron" / "eisen.json").read_text(encoding="utf-8"))

    def hash(self):
        return tg().vingerafdruk(self.map, self.eisenmap)

    def hash_of_nul(self):
        """De vingerafdruk, of nullen als de set er geen heeft (bijvoorbeeld een pad buiten het patroon)."""
        try:
            return self.hash()
        except Exception:  # noqa: BLE001  de toets gaat over de poort, niet over deze hulp
            return "0" * 64


def body(eisenmap="eisen/700-voorbeeld/", criteria=("Een criterium voor de poort.",)):
    lijst = "\n".join(f"{i}. {c}" for i, c in enumerate(criteria, 1))
    return (f"## Story\n\nAls opdrachtgever wil ik iets.\n\nEisen: {eisenmap}\n\n## Acceptatiecriteria\n\n{lijst}\n\n"
            f"## Restrisico\n\n1. Geen criterium.\n")


def draai_main(argv, run):
    regels = []
    try:
        code = tg().main(argv, run=run, schrijf=regels.append)
    except SystemExit as stop:
        code = stop.code if isinstance(stop.code, int) else 1
    return code, "\n".join(str(r) for r in regels)


def poort(repo, run, *issues):
    argv = [a for n in (issues or (700,)) for a in ("--issue", str(n))] + ["--map", str(repo.map)]
    return draai_main(argv, run)


def heeft_regel(tekst, *delen):
    return any(all(d in regel for d in delen) for regel in tekst.splitlines())


# ---------------------------------------------------------------- issue en eisenmap


class IssuesUitBranchEnPullRequest(unittest.TestCase):

    def test_given_numbered_branch_without_pull_request_when_derived_then_only_that_issue(self):
        """TE-3: het nummer aan het begin van de branchnaam."""
        # given / when / then
        for branch, verwacht in (("700-x", [700]), ("4821-poort-test", [4821]), ("9-a", [9])):
            with self.subTest(branch=branch):
                self.assertEqual(tg().issues_uit(branch, None), verwacht)

    def test_given_branch_without_leading_number_when_derived_then_empty(self):
        """TE-3: zonder nummer aan het begin van de branchnaam levert de branch geen issue."""
        # given
        branches = ["main", "dev", "feature/700-x", "x-700", "700x-y", ""]
        # when
        uitkomsten = {b: tg().issues_uit(b, None) for b in branches}
        # then
        self.assertEqual(uitkomsten, {b: [] for b in branches})

    def test_given_every_github_closing_keyword_when_derived_then_union_with_branch(self):
        """TE-3: elk sluitwoord van GitHub telt, hoofdletterongevoelig, samen met de branch."""
        # given
        beschrijving = ("Closes #701\nfixes #702 en RESOLVES #703.\nclose #704, Fixed #705, resolved #706,\n"
                        "closed #707 fix #708 resolve #709")
        # when
        issues = tg().issues_uit("1-x", beschrijving)
        # then
        self.assertEqual(issues, [1] + list(range(701, 710)))

    def test_given_references_without_closing_keyword_when_derived_then_not_counted(self):
        """TE-3: See also, een kaal nummer, een Nederlands sluitwoord en een woord met sluitwoord erin tellen niet."""
        # given
        beschrijving = "See also #800\nZie #801.\nLost #802 op\nencloses #803\nprefixes #804"
        # when
        issues = tg().issues_uit("main", beschrijving)
        # then
        self.assertEqual(issues, [])

    def test_given_same_issue_in_branch_and_description_when_derived_then_once_and_sorted(self):
        """TE-3: de vereniging is gesorteerd en zonder dubbelen."""
        # given
        beschrijving = "Closes #900\nCloses #700\nFixes #900"
        # when
        issues = tg().issues_uit("700-x", beschrijving)
        # then
        self.assertEqual(issues, [700, 900])


class EisenmapUitIssuetekst(unittest.TestCase):

    def test_given_fixed_line_when_read_then_path_of_the_requirements_folder(self):
        """TE-1: de vaste regel `Eisen: eisen/<nr>-<naam>/` op een eigen regel."""
        # given
        for pad in ("eisen/700-voorbeeld/", "eisen/613-vergrendelde-testgevallen/", "eisen/5-a/"):
            tekst = body(pad)
            # when
            gevonden = tg().eisenmap_uit(tekst)
            # then
            with self.subTest(pad=pad):
                self.assertEqual(gevonden, pad)

    def test_given_no_line_or_line_inside_a_sentence_when_read_then_none(self):
        """TE-1: een regel die ontbreekt of midden in een zin staat, telt niet."""
        # given
        teksten = ["## Story\n\nGeen eisenmap.\n",
                   "Zet de regel `Eisen: eisen/700-x/` in het issue.\n",
                   "eisen: eisen/700-x/\n"]
        # when / then
        for tekst in teksten:
            with self.subTest(tekst=tekst):
                self.assertIsNone(tg().eisenmap_uit(tekst))

    def test_given_path_outside_the_requirements_folder_when_read_then_none(self):
        """TE-1: een pad dat buiten `eisen/` wijst of geen `<nr>-<naam>` draagt, telt niet."""
        # given
        teksten = ["Eisen: eisen/../tools/\n", "Eisen: tools/tests/\n", "Eisen: eisen/voorbeeld/\n",
                   "Eisen: /eisen/700-x/\n", "Eisen: geen (lichte vorm)\n"]
        # when / then
        for tekst in teksten:
            with self.subTest(tekst=tekst):
                self.assertIsNone(tg().eisenmap_uit(tekst))


# ---------------------------------------------------------------- vingerafdruk


class Vingerafdruk(unittest.TestCase):

    def test_given_same_files_when_hashed_twice_then_same_sha256_hex(self):
        """TE-7: de vingerafdruk is een sha256 van 64 kleine hexadecimale tekens en vast voor dezelfde set."""
        # given
        repo = Repo(self)
        # when
        eerste, tweede = repo.hash(), repo.hash()
        # then
        self.assertRegex(eerste, r"^[0-9a-f]{64}$")
        self.assertEqual(eerste, tweede)

    def test_given_changed_expected_value_in_test_file_when_hashed_then_different(self):
        """TE-7: een gewijzigde verwachte waarde in een testbestand geeft een andere vingerafdruk."""
        # given
        repo = Repo(self)
        voor = repo.hash()
        # when
        repo.schrijf("tools/tests/test_voorbeeld700.py", GROEN_TESTBESTAND.replace("2 + 2, 4", "2 + 3, 5"))
        # then
        self.assertNotEqual(repo.hash(), voor)

    def test_given_changed_requirement_or_trace_when_hashed_then_different(self):
        """TE-7: een gewijzigde eistekst, herleiding of makersrol geeft een andere vingerafdruk."""
        # given
        repo = Repo(self)
        voor = repo.hash()
        wijzigingen = [
            lambda e: e["eisen"][2].update(tekst="t2"),
            lambda e: e["eisen"][2].update(herleid=["FE-1", "FE-9"]),
            lambda e: e["testgevallen"][0].update(maker="tester"),
        ]
        for wijzig in wijzigingen:
            eisen = basis_eisen()
            wijzig(eisen)
            # when
            repo.schrijf_eisen(eisen)
            # then
            with self.subTest(eisen=eisen):
                self.assertNotEqual(repo.hash(), voor)

    def test_given_crlf_instead_of_lf_when_hashed_then_same(self):
        """TE-7: de vingerafdruk staat los van regeleinden."""
        # given
        lf, crlf = Repo(self), Repo(self)
        crlf.schrijf("tools/tests/test_voorbeeld700.py", GROEN_TESTBESTAND, newline="\r\n")
        crlf.schrijf_eisen(basis_eisen(), newline="\r\n")
        # when / then
        self.assertIn(b"\r\n", (crlf.map / "tools/tests/test_voorbeeld700.py").read_bytes())
        self.assertEqual(lf.hash(), crlf.hash())

    def test_given_two_files_with_swapped_contents_when_hashed_then_different(self):
        """TE-7: de vingerafdruk telt pad en inhoud samen, niet alleen de inhoud."""
        # given
        eisen = basis_eisen()
        eisen["testgevallen"] = [{"bestand": "tools/tests/test_a700.py", "maker": "test engineer"},
                                 {"bestand": "tools/tests/test_b700.py", "maker": "test engineer"}]
        een = Repo(self, eisen=eisen, bestanden={"tools/tests/test_a700.py": "x = 1\n",
                                                 "tools/tests/test_b700.py": "y = 2\n"})
        twee = Repo(self, eisen=eisen, bestanden={"tools/tests/test_a700.py": "y = 2\n",
                                                  "tools/tests/test_b700.py": "x = 1\n"})
        # when / then
        self.assertNotEqual(een.hash(), twee.hash())

    def test_given_boundary_between_two_files_moved_when_hashed_then_different(self):
        """TE-7: inhoud die van het ene naar het andere bestand schuift, geeft een andere vingerafdruk."""
        # given
        eisen = basis_eisen()
        eisen["testgevallen"] = [{"bestand": "tools/tests/test_a700.py", "maker": "test engineer"},
                                 {"bestand": "tools/tests/test_b700.py", "maker": "test engineer"}]
        een = Repo(self, eisen=eisen, bestanden={"tools/tests/test_a700.py": "ab\n",
                                                 "tools/tests/test_b700.py": "c\n"})
        twee = Repo(self, eisen=eisen, bestanden={"tools/tests/test_a700.py": "a\n",
                                                  "tools/tests/test_b700.py": "bc\n"})
        # when / then
        self.assertNotEqual(een.hash(), twee.hash())

    def test_given_file_not_named_in_requirements_when_changed_then_same(self):
        """TE-7: een testbestand dat het eisenbestand niet noemt, telt niet mee."""
        # given
        repo = Repo(self)
        repo.schrijf("tools/tests/test_ander.py", "x = 1\n")
        voor = repo.hash()
        # when
        repo.schrijf("tools/tests/test_ander.py", "x = 2\n")
        # then
        self.assertEqual(repo.hash(), voor)


# ---------------------------------------------------------------- testgevallen in een bestand


class TestgevallenInBestand(unittest.TestCase):

    def test_given_test_methods_with_ids_in_docstring_when_parsed_then_name_and_ids(self):
        """TE-35: elk testgeval noemt zijn eisen vooraan in de docstring, voor de dubbele punt."""
        # given
        bron = textwrap.dedent('''
            import unittest

            class Een(unittest.TestCase):
                def test_a(self):
                    """TE-4: tekst die TE-9 noemt."""

                def test_b(self):
                    """TE-2, TE-11: twee eisen."""

                def helper(self):
                    """TE-3: geen testmethode."""

            class Twee(unittest.TestCase):
                def test_a(self):
                    """FE-1: wijst een laag te hoog."""

                def test_zonder_docstring(self):
                    pass

                def test_zonder_id(self):
                    """Alleen tekst."""

            def test_los():
                """TE-5: geen methode van een klasse."""
            ''')
        # when
        gevonden = tg().testgevallen_in(bron)
        # then
        self.assertEqual(gevonden, {"Een.test_a": ["TE-4"], "Een.test_b": ["TE-2", "TE-11"],
                                    "Twee.test_a": ["FE-1"]})


# ---------------------------------------------------------------- ketencontrole


def keten(*eisen, criteria=("AC-1",)):
    return {"criteria": [{"id": c, "tekst": c} for c in criteria], "eisen": list(eisen),
            "testgevallen": [{"bestand": "tools/tests/test_x.py", "maker": "test engineer"}]}


def be(id_, herleid=("AC-1",), moscow="Must"):
    return {"id": id_, "laag": "business", "moscow": moscow, "tekst": id_, "herleid": list(herleid),
            "maker": "business-analist"}


def fe(id_, herleid):
    return {"id": id_, "laag": "functioneel", "tekst": id_, "herleid": list(herleid), "maker": "architect"}


def te(id_, herleid):
    return {"id": id_, "laag": "technisch", "tekst": id_, "herleid": list(herleid), "maker": "test engineer"}


def heeft_melding(meldingen, *delen):
    return any(all(d in m for d in delen) for m in meldingen)


class Keten(unittest.TestCase):

    def test_given_complete_chain_when_checked_then_no_gaps(self):
        """TE-30: een volledige keten van criterium tot testgeval geeft geen melding."""
        # given
        eisen = keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]))
        # when
        gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
        # then
        self.assertEqual(gaten, [])

    def test_given_criterion_without_business_requirement_when_checked_then_gap_names_it(self):
        """TE-29: een criterium zonder business-eis geeft een melding met dat criterium."""
        # given
        for nummer in (2, 7):
            ac = f"AC-{nummer}"
            eisen = keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]), criteria=("AC-1", ac))
            # when
            gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
            # then
            with self.subTest(ac=ac):
                self.assertEqual(len(gaten), 1, gaten)
                self.assertTrue(heeft_melding(gaten, ac, "business"), gaten)

    def test_given_criterion_with_only_wont_requirements_when_checked_then_gap_names_it(self):
        """TE-29: een criterium waaronder alleen Won't-eisen hangen, telt als criterium zonder business-eis."""
        # given
        for nummer in (2, 5):
            ac = f"AC-{nummer}"
            eisen = keten(be("BE-1"), be("BE-8", herleid=[ac], moscow="Won't"),
                          be("BE-9", herleid=[ac], moscow="Won't"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]),
                          criteria=("AC-1", ac))
            # when
            gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
            # then
            with self.subTest(ac=ac):
                self.assertEqual(len(gaten), 1, gaten)
                self.assertTrue(heeft_melding(gaten, ac, "business"), gaten)

    def test_given_must_or_should_business_without_functional_when_checked_then_gap(self):
        """TE-30: een Must- of Should-business-eis zonder functionele eis geeft een melding."""
        # given
        for moscow in ("Must", "Should"):
            eisen = keten(be("BE-1"), be("BE-4", moscow=moscow), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]))
            # when
            gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
            # then
            with self.subTest(moscow=moscow):
                self.assertEqual(len(gaten), 1, gaten)
                self.assertTrue(heeft_melding(gaten, "BE-4", "functioneel"), gaten)

    def test_given_could_business_without_functional_when_checked_then_no_gap(self):
        """TE-30: een Could-business-eis hoeft geen functionele eis te hebben."""
        # given
        eisen = keten(be("BE-1"), be("BE-2", moscow="Could"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]))
        # when
        gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
        # then
        self.assertEqual(gaten, [])

    def test_given_functional_without_technical_when_checked_then_gap_names_it(self):
        """TE-30: een functionele eis naar een Must-eis zonder technische eis geeft een melding met die eis."""
        # given
        eisen = keten(be("BE-1"), fe("FE-1", ["BE-1"]), fe("FE-6", ["BE-1"]), te("TE-1", ["FE-1"]))
        # when
        gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
        # then
        self.assertEqual(len(gaten), 1, gaten)
        self.assertTrue(heeft_melding(gaten, "FE-6", "technisch"), gaten)

    def test_given_technical_without_test_case_when_checked_then_gap_names_it(self):
        """TE-30: een technische eis zonder testgeval geeft een melding met die eis."""
        # given
        eisen = keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]), te("TE-8", ["FE-1"]))
        # when
        gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
        # then
        self.assertEqual(len(gaten), 1, gaten)
        self.assertTrue(heeft_melding(gaten, "TE-8", "testgeval"), gaten)

    def test_given_reference_to_unknown_id_when_checked_then_gap_names_both(self):
        """TE-31: een herleiding of testgeval naar een id die niet bestaat, geeft een melding met beide."""
        # given
        gevallen = [
            (keten(be("BE-1"), fe("FE-1", ["BE-1", "BE-77"]), te("TE-1", ["FE-1"])),
             {"K.test_a": ["TE-1"]}, ("FE-1", "BE-77")),
            (keten(be("BE-1", herleid=["AC-1", "AC-9"]), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"])),
             {"K.test_a": ["TE-1"]}, ("BE-1", "AC-9")),
            (keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"])),
             {"K.test_a": ["TE-1"], "K.test_spook": ["TE-42"]}, ("K.test_spook", "TE-42")),
        ]
        for eisen, testgevallen, delen in gevallen:
            # when
            gaten = tg().controleer_keten(eisen, testgevallen)
            # then
            with self.subTest(delen=delen):
                self.assertTrue(heeft_melding(gaten, *delen), gaten)

    def test_given_reference_that_skips_a_layer_when_checked_then_gap_names_both(self):
        """TE-32: een herleiding die niet naar de laag direct erboven wijst, geeft een melding."""
        # given
        gevallen = [
            (keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]), te("TE-2", ["BE-1"])),
             {"K.test_a": ["TE-1"], "K.test_b": ["TE-2"]}, ("TE-2", "BE-1")),
            (keten(be("BE-1"), fe("FE-1", ["BE-1"]), fe("FE-2", ["AC-1"]), te("TE-1", ["FE-1", "FE-2"])),
             {"K.test_a": ["TE-1"]}, ("FE-2", "AC-1")),
            (keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"])),
             {"K.test_a": ["TE-1"], "K.test_b": ["FE-1"]}, ("K.test_b", "FE-1")),
            (keten(be("BE-1"), be("BE-2", herleid=["BE-1"]), fe("FE-1", ["BE-1", "BE-2"]), te("TE-1", ["FE-1"])),
             {"K.test_a": ["TE-1"]}, ("BE-2", "BE-1")),
        ]
        for eisen, testgevallen, delen in gevallen:
            # when
            gaten = tg().controleer_keten(eisen, testgevallen)
            # then
            with self.subTest(delen=delen):
                self.assertTrue(heeft_melding(gaten, *delen), gaten)

    def test_given_wont_business_without_children_when_checked_then_no_gap(self):
        """TE-33: een Won't-eis telt niet mee, ook niet een eis of testgeval dat alleen naar Won't herleidt."""
        # given
        eisen = keten(be("BE-1"), be("BE-9", moscow="Won't"), fe("FE-1", ["BE-1"]), fe("FE-9", ["BE-9"]),
                      te("TE-1", ["FE-1"]), te("TE-9", ["FE-9"]))
        # when
        gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
        # then
        self.assertEqual(gaten, [])

    def test_given_several_gaps_when_checked_then_all_reported_in_one_run(self):
        """TE-34: alle gaten van een run tegelijk, elk met de id en de laag die ontbreekt."""
        # given
        eisen = keten(be("BE-1"), be("BE-3", moscow="Should"), fe("FE-1", ["BE-1"]), fe("FE-5", ["BE-1"]),
                      te("TE-1", ["FE-1"]), te("TE-6", ["FE-1"]), criteria=("AC-1", "AC-4"))
        # when
        gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
        # then
        self.assertEqual(len(gaten), 4, gaten)
        for delen in (("AC-4", "business"), ("BE-3", "functioneel"), ("FE-5", "technisch"),
                      ("TE-6", "testgeval")):
            with self.subTest(delen=delen):
                self.assertTrue(heeft_melding(gaten, *delen), gaten)

    def test_given_requirement_or_test_file_without_maker_when_checked_then_gap_names_it(self):
        """TE-10: elke eis en elk testbestand in het eisenbestand draagt de rol van zijn maker."""
        # given
        zonder_fe = keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]))
        del zonder_fe["eisen"][1]["maker"]
        leeg_te = keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]))
        leeg_te["eisen"][2]["maker"] = "  "
        zonder_bestand = keten(be("BE-1"), fe("FE-1", ["BE-1"]), te("TE-1", ["FE-1"]))
        del zonder_bestand["testgevallen"][0]["maker"]
        for eisen, delen in ((zonder_fe, ("FE-1", "maker")), (leeg_te, ("TE-1", "maker")),
                             (zonder_bestand, ("tools/tests/test_x.py", "maker"))):
            # when
            gaten = tg().controleer_keten(eisen, {"K.test_a": ["TE-1"]})
            # then
            with self.subTest(delen=delen):
                self.assertTrue(heeft_melding(gaten, *delen), gaten)

    def test_given_requirements_of_this_issue_when_checked_then_chain_is_complete(self):
        """TE-30: de eigen eisenketen van #613 is volledig, met de testbestanden die zij noemt."""
        # given
        eisen = json.loads((WORTEL / "eisen" / "613-vergrendelde-testgevallen" / "bron" / "eisen.json")
                           .read_text(encoding="utf-8"))
        testgevallen = {}
        for item in eisen["testgevallen"]:
            testgevallen.update(tg().testgevallen_in((WORTEL / item["bestand"]).read_text(encoding="utf-8")))
        # when
        gaten = tg().controleer_keten(eisen, testgevallen)
        # then
        self.assertEqual(gaten, [])


# ---------------------------------------------------------------- akkoord


H1 = "1" * 64
H2 = "2" * 64
MAKERS = {"business-analist", "architect", "test engineer"}
SCHRIJVERS = {"agent0", "agent1", "agent2", "teamlid", "lezer"}


class Akkoord(unittest.TestCase):

    def beoordeel(self, comments, huidig=H1, schrijvers=SCHRIJVERS):
        return tg().beoordeel_akkoord(comments, huidig, MAKERS, schrijvers)

    def test_given_review_by_login_without_write_access_when_judged_then_not_counted(self):
        """TE-11: een tegenlezing telt alleen van een login met schrijfrechten."""
        # given
        comments = akkoord(H1)
        # when
        meldingen = self.beoordeel(comments, schrijvers=SCHRIJVERS - {"agent1"})
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_approval_by_login_without_write_access_when_judged_then_no_approval(self):
        """TE-12: een goedkeuring van een login zonder schrijfrechten telt niet."""
        # given
        comments = akkoord(H1)
        # when
        meldingen = self.beoordeel(comments, schrijvers=SCHRIJVERS - {"teamlid"})
        # then
        self.assertTrue(heeft_melding(meldingen, "geen goedkeuring"), meldingen)

    def test_given_edited_approval_comment_when_judged_then_no_approval(self):
        """TE-12: een goedkeuring in een comment die na plaatsing is bewerkt, telt niet."""
        # given
        comments = akkoord(H1)
        comments[2] = comment(comments[2]["body"], 3, login="teamlid", bewerkt=True)
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "geen goedkeuring"), meldingen)

    def test_given_review_placed_after_the_approval_when_judged_then_not_counted(self):
        """TE-11: een tegenlezing telt alleen als zij voor de goedkeuring staat."""
        # given
        lezingen = akkoord(H1)
        comments = [lezingen[0], comment(f"Testgevallen goedgekeurd: {H1}", 2, login="teamlid"),
                    comment(f"Tegenlezing eisen, semantiek-specialist: akkoord {H1}", 3, login="agent1")]
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_maker_role_written_differently_when_judged_then_still_a_maker(self):
        """TE-11: rollen worden genormaliseerd; `test-engineer` en `Test  Engineer` zijn de maker `test engineer`."""
        # given
        for variant in ("test-engineer", "Test  Engineer", "test_engineer", " test engineer "):
            comments = akkoord(H1, rollen=("tester", variant))
            # when
            meldingen = self.beoordeel(comments)
            # then
            with self.subTest(variant=variant):
                self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_one_role_written_two_ways_when_judged_then_counted_once(self):
        """TE-11: twee schrijfwijzen van dezelfde rol zijn een rol."""
        # given
        comments = akkoord(H1, rollen=("semantiek-specialist", "Semantiek specialist"))
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_two_reviews_and_approval_on_current_hash_when_judged_then_no_message(self):
        """TE-11: twee tegenlezingen van verschillende rollen en een goedkeuring op de huidige hash volstaan."""
        # given
        comments = akkoord(H1)
        # when / then
        self.assertEqual(self.beoordeel(comments), [])

    def test_given_no_approval_when_judged_then_no_approval_message(self):
        """TE-12: zonder regel `Testgevallen goedgekeurd: <hash>` volgt "geen goedkeuring"."""
        # given
        comments = akkoord(H1)[:2] + [comment("Ziet er goed uit.", 9)]
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "geen goedkeuring"), meldingen)

    def test_given_approval_line_inside_a_sentence_when_judged_then_not_counted(self):
        """TE-12: de goedkeuring telt alleen als eigen regel."""
        # given
        comments = akkoord(H1)[:2] + [comment(f"Plak `Testgevallen goedgekeurd: {H1}` als je akkoord bent.", 9)]
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "geen goedkeuring"), meldingen)

    def test_given_approval_on_other_hash_when_judged_then_changed_after_approval(self):
        """TE-12: wijkt de goedgekeurde hash af van de vingerafdruk, dan "testgevallen gewijzigd na akkoord"."""
        # given
        comments = akkoord(H1)
        # when
        meldingen = self.beoordeel(comments, huidig=H2)
        # then
        self.assertTrue(heeft_melding(meldingen, "testgevallen gewijzigd na akkoord"), meldingen)

    def test_given_later_invalid_approval_on_other_hash_when_judged_then_the_latest_valid_one_counts(self):
        """TE-12: een latere goedkeuring van een login zonder schrijfrechten of in een bewerkte comment telt niet."""
        # given
        geldig = akkoord(H1)
        gevallen = {
            "buiten schrijvers": comment(f"Testgevallen goedgekeurd: {H2}", 30, login="buitenstaander"),
            "bewerkt": comment(f"Testgevallen goedgekeurd: {H2}", 30, login="teamlid", bewerkt=True),
            "midden in een zin": comment(f"Ik zet straks `Testgevallen goedgekeurd: {H2}` neer.", 30, login="teamlid"),
        }
        for naam, later in gevallen.items():
            # when
            meldingen = self.beoordeel(geldig + [later], huidig=H1)
            # then
            with self.subTest(geval=naam):
                self.assertEqual(meldingen, [])

    def test_given_later_approval_on_old_hash_when_judged_then_the_latest_counts(self):
        """TE-12: de laatste goedkeuring telt; een latere op een oude hash laat de aftekening falen."""
        # given
        comments = akkoord(H2, begin=1) + [comment(f"Testgevallen goedgekeurd: {H1}", 30, login="teamlid")]
        # when
        meldingen = self.beoordeel(comments, huidig=H2)
        # then
        self.assertTrue(heeft_melding(meldingen, "testgevallen gewijzigd na akkoord"), meldingen)

    def test_given_new_cycle_on_new_hash_when_judged_then_new_approval_replaces_old(self):
        """TE-12: een nieuwe goedkeuring met nieuwe tegenlezingen vervangt de vorige."""
        # given
        comments = akkoord(H1, begin=1) + akkoord(H2, rollen=("tester", "schrijfstijl"), begin=20)
        # when / then
        self.assertEqual(self.beoordeel(comments, huidig=H2), [])

    def test_given_reviews_on_old_hash_only_when_judged_then_review_message(self):
        """TE-12: tegenlezingen op een oude hash tellen niet voor een nieuwe goedkeuring."""
        # given
        comments = akkoord(H1, begin=1) + [comment(f"Testgevallen goedgekeurd: {H2}", 30, login="teamlid")]
        # when
        meldingen = self.beoordeel(comments, huidig=H2)
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_one_review_when_judged_then_review_message(self):
        """TE-11: een tegenlezing is te weinig."""
        # given
        comments = akkoord(H1, rollen=("tester",))
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_two_reviews_with_the_same_role_when_judged_then_review_message(self):
        """TE-11: twee tegenlezingen moeten van verschillende rollen zijn."""
        # given
        comments = akkoord(H1, rollen=("tester", "tester"))
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_review_by_a_maker_role_when_judged_then_not_counted(self):
        """TE-11: een tegenlezing door een rol die bij de makers staat, telt niet, ook niet in andere hoofdletters."""
        # given
        for maker in ("test engineer", "Test Engineer", "architect"):
            comments = akkoord(H1, rollen=("tester", maker))
            # when
            meldingen = self.beoordeel(comments)
            # then
            with self.subTest(maker=maker):
                self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_edited_review_comment_when_judged_then_not_counted(self):
        """TE-11: een tegenlezing in een comment die na plaatsing is bewerkt, telt niet."""
        # given
        comments = akkoord(H1)
        comments[1] = comment(comments[1]["body"], 2, login="agent1", bewerkt=True)
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_rejecting_review_when_judged_then_not_counted(self):
        """TE-11: alleen het oordeel akkoord telt."""
        # given
        comments = akkoord(H1)
        comments[0] = comment(f"Tegenlezing eisen, tester: afgekeurd {H1}", 1, login="agent0")
        # when
        meldingen = self.beoordeel(comments)
        # then
        self.assertTrue(heeft_melding(meldingen, "tegenlezing"), meldingen)

    def test_given_review_line_among_other_text_when_judged_then_counted(self):
        """TE-11: een tegenlezing staat als eigen regel in een comment die ook andere tekst draagt."""
        # given
        comments = akkoord(H1)
        comments[0] = comment(f"## Tegenlezing\n\nGeen bevindingen.\n\nTegenlezing eisen, tester: akkoord {H1}\n", 1,
                              login="agent0")
        # when / then
        self.assertEqual(self.beoordeel(comments), [])


# ---------------------------------------------------------------- testbestand draaien


def bestand_met(klassebody, kop="import unittest\n"):
    return (kop + "\n\nclass Voorbeeld(unittest.TestCase):\n\n" + textwrap.indent(textwrap.dedent(klassebody), "    ")
            + "\n\nif __name__ == \"__main__\":\n    unittest.main()\n")


class TestbestandDraaien(unittest.TestCase):

    def draai(self, inhoud, pad="tools/tests/test_voorbeeld700.py"):
        repo = Repo(self, bestanden={pad: inhoud})
        return tg().draai_testbestand(repo.map, pad)

    def test_given_any_test_file_when_run_then_isolated_python_runs_the_module_as_runner(self):
        """TE-13: het testbestand draait via `-I` met de module zelf als runner, in de kopie."""
        # given
        repo = Repo(self)
        gevraagd = []

        def spion(cmd, cwd=None):
            gevraagd.append(([str(c) for c in cmd], cwd))
            return echt(cmd, cwd)
        # when
        meldingen = tg().draai_testbestand(repo.map, "tools/tests/test_voorbeeld700.py", run=spion)
        # then
        self.assertEqual(meldingen, [])
        [(cmd, cwd)] = gevraagd
        self.assertIn("-I", cmd)
        self.assertTrue(any(pathlib.Path(t).resolve() == SCRIPT.resolve() for t in cmd if t.endswith(".py")), cmd)
        self.assertEqual(cmd[cmd.index("--draai-testbestand") + 1], "tools/tests/test_voorbeeld700.py")
        self.assertEqual(pathlib.Path(cwd).resolve(), repo.map.resolve())

    def test_given_fake_unittest_module_in_the_copy_when_run_then_red_test_stays_red(self):
        """TE-13: een `unittest.py` in de kopie kan een rode test niet groen maken."""
        # given
        nep = ('import sys\n'
               'class TestCase:\n    pass\n'
               'def main(*a, **k):\n'
               '    print("test_rood (tools.tests.test_voorbeeld700.Voorbeeld.test_rood) ... ok")\n'
               '    print("Ran 1 test in 0.001s\\n\\nOK")\n    sys.exit(0)\n'
               'if __name__ == "__main__":\n    main()\n')
        inhoud = bestand_met('''
            def test_rood(self):
                """TE-1: a."""
                self.assertEqual(1, 2)
            ''')
        repo = Repo(self, bestanden={"tools/tests/test_voorbeeld700.py": inhoud, "unittest.py": nep,
                                     "tools/tests/unittest.py": nep, "tools/unittest.py": nep})
        # when
        meldingen = tg().draai_testbestand(repo.map, "tools/tests/test_voorbeeld700.py")
        # then
        self.assertTrue(heeft_melding(meldingen, "tools/tests/test_voorbeeld700.py"), meldingen)

    def test_given_all_named_tests_pass_when_run_then_no_message(self):
        """TE-13: elk testgeval gedraaid en geslaagd geeft geen melding."""
        # given
        inhoud = bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)

            def test_b(self):
                """TE-1: b."""
                self.assertEqual(1, 1)
            ''')
        # when / then
        self.assertEqual(self.draai(inhoud), [])

    def test_given_a_failing_test_when_run_then_message_with_file_and_test(self):
        """TE-13: een mislukte test geeft een melding met het bestand en de test."""
        # given
        inhoud = bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)

            def test_rood_7(self):
                """TE-1: b."""
                self.assertEqual(1, 2)
            ''')
        # when
        meldingen = self.draai(inhoud)
        # then
        self.assertTrue(heeft_melding(meldingen, "tools/tests/test_voorbeeld700.py", "test_rood_7"), meldingen)

    def test_given_an_error_in_a_test_when_run_then_message(self):
        """TE-13: een fout in een test telt als niet geslaagd."""
        # given
        inhoud = bestand_met('''
            def test_fout(self):
                """TE-1: a."""
                raise RuntimeError("stuk")
            ''')
        # when / then
        self.assertTrue(heeft_melding(self.draai(inhoud), "tools/tests/test_voorbeeld700.py"))

    def test_given_a_skipped_test_when_run_then_message(self):
        """TE-13: een overgeslagen test laat de controle falen."""
        # given
        inhoud = bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)

            @unittest.skip("later")
            def test_b(self):
                """TE-1: b."""
                self.assertTrue(True)
            ''')
        # when
        meldingen = self.draai(inhoud)
        # then
        self.assertTrue(heeft_melding(meldingen, "overgeslagen"), meldingen)

    def test_given_a_skip_without_requirement_id_when_run_then_message(self):
        """TE-13: ook een overgeslagen test zonder eis in de docstring telt."""
        # given
        inhoud = bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)

            def test_hulp(self):
                self.skipTest("geen zin")
            ''')
        # when
        meldingen = self.draai(inhoud)
        # then
        self.assertTrue(heeft_melding(meldingen, "overgeslagen"), meldingen)

    def test_given_expected_failure_on_a_test_case_when_run_then_message(self):
        """TE-13: een testgeval dat als verwachte mislukking draait, is niet geslaagd."""
        # given
        inhoud = bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)

            @unittest.expectedFailure
            def test_verwacht_rood(self):
                """TE-1: b."""
                self.assertEqual(1, 2)
            ''')
        # when
        meldingen = self.draai(inhoud)
        # then
        self.assertTrue(heeft_melding(meldingen, "test_verwacht_rood"), meldingen)

    def test_given_file_without_tests_when_run_then_message(self):
        """TE-13: een bestand zonder gedraaide test faalt."""
        # given
        inhoud = "import unittest\n\nWAARDE = 1\n\nif __name__ == \"__main__\":\n    unittest.main()\n"
        # when
        meldingen = self.draai(inhoud)
        # then
        self.assertTrue(heeft_melding(meldingen, "tools/tests/test_voorbeeld700.py"), meldingen)

    def test_given_file_that_exits_cleanly_on_import_when_run_then_message(self):
        """TE-13: een bestand dat bij het laden stil stopt met code 0, heeft geen test gedraaid."""
        # given
        inhoud = bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)
            ''', kop="import os\nimport unittest\nos._exit(0)\n")
        # when
        meldingen = self.draai(inhoud)
        # then
        self.assertTrue(heeft_melding(meldingen, "tools/tests/test_voorbeeld700.py"), meldingen)

    def test_given_named_test_case_that_never_runs_when_run_then_message_names_it(self):
        """TE-13: een testgeval met een eis in de docstring dat niet bij naam draait, geeft een melding."""
        # given
        inhoud = bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)
            ''') + textwrap.dedent('''

            class GeenTestCase:
                def test_onzichtbaar_9(self):
                    """TE-1: draait nooit, want de klasse is geen TestCase."""
                    assert False
            ''')
        # when
        meldingen = self.draai(inhoud)
        # then
        self.assertTrue(heeft_melding(meldingen, "test_onzichtbaar_9"), meldingen)

    def test_given_syntax_error_when_run_then_message(self):
        """TE-13: een bestand dat niet laadt, faalt."""
        # given
        inhoud = "import unittest\n\nclass K(unittest.TestCase):\n    def test_a(self)\n        pass\n"
        # when / then
        self.assertTrue(heeft_melding(self.draai(inhoud), "tools/tests/test_voorbeeld700.py"))


# ---------------------------------------------------------------- de poort per issue, via main


class PoortPerIssue(unittest.TestCase):

    def groen(self, repo=None, nummer=700):
        repo = repo or Repo(self)
        return repo, NepGitHub(issues={nummer: body(repo.eisenmap)}, comments={nummer: akkoord(repo.hash())})

    def test_given_complete_approved_green_set_when_checked_then_exit_zero(self):
        """TE-14: koppeling, keten, akkoord en testuitslag in orde geeft exitcode 0."""
        # given
        repo, gh = self.groen()
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 0, uit)
        self.assertTrue(gh.gevraagd, "de issuetekst en de comments komen van GitHub")

    def test_given_issue_without_line_but_folder_in_commit_when_checked_then_exit_one_with_issue_and_step(self):
        """TE-5, TE-6: een issue zonder regel terwijl zijn eisenmap in de commit staat, faalt met stap 1 (#614)."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: "## Story\n\nGeen regel.\n"}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)

    def test_given_requirements_folder_missing_in_commit_when_checked_then_message_with_path(self):
        """TE-5, TE-6: een eisenmap die niet in de commit staat, faalt met het pad, het issue en stap 1."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body("eisen/700-ander/")}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "eisen/700-ander/", "stap 1"), uit)

    def test_given_requirements_file_missing_when_checked_then_message_with_path(self):
        """TE-5: een eisenmap zonder `bron/eisen.json` faalt met dat pad."""
        # given
        repo, gh = self.groen()
        (repo.map / repo.eisenmap / "bron" / "eisen.json").unlink()
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "eisen.json"), uit)

    def test_given_named_test_file_missing_when_checked_then_message_with_path(self):
        """TE-5, TE-6: een genoemd testbestand dat ontbreekt, faalt met het pad, het issue en de stap."""
        # given
        eisen = basis_eisen()
        eisen["testgevallen"].append({"bestand": "tools/tests/test_ontbreekt_4711.py", "maker": "test engineer"})
        repo = Repo(self, eisen=eisen)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash_of_nul())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "tools/tests/test_ontbreekt_4711.py", "stap 1"), uit)

    def test_given_no_test_files_named_when_checked_then_exit_one(self):
        """TE-5: een eisenbestand zonder testbestand faalt, ook voor een kleine taak."""
        # given
        eisen = basis_eisen()
        eisen["testgevallen"] = []
        repo = Repo(self, eisen=eisen)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)

    def test_given_named_file_outside_the_tests_folder_pattern_when_checked_then_message_with_path(self):
        """TE-5: een genoemd bestand buiten `tools/tests/test_<naam>.py` faalt met het pad, ook als het bestaat."""
        # given
        for pad in ("tools/scripts/test_ander.py", "tools/tests/hulp.py", "tools/tests/sub/test_x.py",
                    "tools/tests/../tests/test_voorbeeld700.py"):
            eisen = basis_eisen(bestand=pad)
            repo = Repo(self, eisen=eisen, bestanden={pad: GROEN_TESTBESTAND,
                                                      "tools/tests/test_voorbeeld700.py": GROEN_TESTBESTAND})
            gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash_of_nul())})
            # when
            code, uit = poort(repo, gh)
            # then
            with self.subTest(pad=pad):
                self.assertEqual(code, 1)
                self.assertTrue(heeft_regel(uit, "#700", pad), uit)

    def test_given_github_unreachable_when_checked_then_exit_one_with_reason(self):
        """TE-5, TE-6: is GitHub niet bereikbaar, dan faalt de controle met de reden van gh."""
        # given
        repo = Repo(self)
        gh = NepGitHub(fout="error connecting to api.github.com: dial tcp 4711")
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)
        self.assertIn("dial tcp 4711", uit)

    def test_given_unknown_issue_when_checked_then_exit_one_naming_it(self):
        """TE-5, TE-6: een issue dat GitHub niet kent, faalt met het nummer."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={}, comments={})
        # when
        code, uit = poort(repo, gh, 7123)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#7123"), uit)

    def test_given_expected_value_changed_after_approval_when_checked_then_changed_after_approval(self):
        """TE-14, TE-6: een verwachte waarde gewijzigd na het akkoord geeft "testgevallen gewijzigd na akkoord"."""
        # given
        repo, gh = self.groen()
        repo.schrijf("tools/tests/test_voorbeeld700.py", GROEN_TESTBESTAND.replace("2 + 2, 4", "2 + 3, 5"))
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "testgevallen gewijzigd na akkoord"), uit)

    def test_given_trace_changed_after_approval_when_checked_then_changed_after_approval(self):
        """TE-14: een herleiding gewijzigd na het akkoord laat de aftekening falen."""
        # given
        repo, gh = self.groen()
        eisen = repo.eisen()
        eisen["eisen"][0]["moscow"] = "Should"
        repo.schrijf_eisen(eisen)
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertIn("testgevallen gewijzigd na akkoord", uit)

    def test_given_no_approval_comment_when_checked_then_no_approval_message(self):
        """TE-14, TE-6: zonder goedkeuring faalt de poort met "geen goedkeuring" bij het issue."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())[:2]})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "geen goedkeuring", "stap 1"), uit)

    def test_given_review_by_role_of_the_test_file_maker_when_checked_then_exit_one(self):
        """TE-14, TE-10: de makers komen uit het eisenbestand, ook de maker van een testbestand."""
        # given
        eisen = basis_eisen()
        eisen["testgevallen"][0]["maker"] = "testpersona-4711"
        repo = Repo(self, eisen=eisen)
        gh = NepGitHub(issues={700: body()},
                       comments={700: akkoord(repo.hash(), rollen=("tester", "testpersona-4711"))})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "tegenlezing"), uit)

    def test_given_gap_in_the_chain_when_checked_then_message_with_issue_and_id(self):
        """TE-14, TE-6: een gat in de keten faalt met het issue en de eis waar de keten breekt."""
        # given
        eisen = basis_eisen()
        eisen["eisen"].append({"id": "FE-31", "laag": "functioneel", "tekst": "x", "herleid": ["BE-1"],
                               "maker": "architect"})
        repo = Repo(self, eisen=eisen)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "FE-31"), uit)

    def test_given_approved_set_with_red_test_when_checked_then_message_with_step_five(self):
        """TE-14, TE-6: een goedgekeurde set met een rode test faalt; de melding noemt het bestand en stap 5."""
        # given
        rood = GROEN_TESTBESTAND.replace("2 + 2, 4", "2 + 2, 5")
        repo = Repo(self, bestanden={"tools/tests/test_voorbeeld700.py": rood})
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "tools/tests/test_voorbeeld700.py", "stap 5"), uit)

    def test_given_two_issues_and_one_fails_when_checked_then_exit_one_naming_only_that_issue(self):
        """TE-14: elk issue doorloopt de controle apart, en de poort slaagt alleen als elk issue slaagt."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body(), 7001: "Eisen: geen."},
                       comments={700: akkoord(repo.hash()), 7001: []})
        # when
        code, uit = poort(repo, gh, 700, 7001)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#7001", "stap 1"), uit)
        self.assertFalse(any(re.search(r"#700\b", r) and "stap" in r for r in uit.splitlines()), uit)

    def test_given_two_issues_sharing_an_approved_folder_when_checked_then_exit_zero(self):
        """TE-14: twee issues die elk slagen, geven samen exitcode 0."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body(), 702: body()},
                       comments={700: akkoord(repo.hash()), 702: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh, 700, 702)
        # then
        self.assertEqual(code, 0, uit)

    def test_given_no_issue_when_checked_then_exit_one(self):
        """TE-14: een lege set issues faalt."""
        # given
        repo = Repo(self)
        # when
        code, uit = draai_main(["--map", str(repo.map)], NepGitHub())
        # then
        self.assertNotEqual(code, 0)


class GeenVrijstelling(unittest.TestCase):

    def test_given_light_form_marker_and_folder_in_commit_when_checked_then_fails_at_step_one(self):
        """TE-15: een markering voor de lichte vorm zet de controle niet uit zolang de eisenmap er staat (#614)."""
        # given
        repo = Repo(self)
        for tekst in ("Testgevallen: geen (lichte vorm)\n", "Eisen: geen (lichte vorm)\n",
                      "Eisen: geen\nLichte vorm: typefout.\n"):
            gh = NepGitHub(issues={700: tekst}, comments={700: akkoord(repo.hash())})
            # when
            code, uit = poort(repo, gh)
            # then
            with self.subTest(tekst=tekst):
                self.assertEqual(code, 1)
                self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)

    def test_given_old_low_numbered_issue_without_line_when_checked_then_light_route(self):
        """TE-15: een oud issue zonder regel volgt de lichte route, net als een nieuw (gewijzigd door #614)."""
        # given
        repo = Repo(self)
        for nummer in (1, 12, 280, 612):
            gh = NepGitHub(issues={nummer: "## Story\n\nOud issue.\n"}, comments={nummer: []})
            # when
            code, uit = poort(repo, gh, nummer)
            # then
            with self.subTest(nummer=nummer):
                self.assertEqual(code, 0, uit)
                self.assertTrue(heeft_regel(uit, f"#{nummer}", "lichte route"), uit)


# ---------------------------------------------------------------- leesoverzicht bij --vingerafdruk


OVERZICHT_TESTBESTAND = bestand_met('''
    def test_a(self):
        """TE-1: a."""
        self.assertTrue(True)

    def test_b(self):
        """TE-1: b."""
        self.assertTrue(True)

    def test_c(self):
        """TE-2: c."""
        self.assertEqual(1, 2)

    def test_d(self):
        """TE-2: d."""
        self.assertTrue(True)

    def test_e(self):
        """TE-2: e."""
        self.assertTrue(True)
    ''')


def overzicht_eisen():
    return {
        "issue": 700,
        "criteria": [{"id": "AC-1", "tekst": "een"}, {"id": "AC-2", "tekst": "twee"}],
        "eisen": [be("BE-1"), be("BE-2", herleid=["AC-2"], moscow="Should"), fe("FE-1", ["BE-1"]),
                  fe("FE-2", ["BE-2"]), te("TE-1", ["FE-1"]), te("TE-2", ["FE-2"])],
        "testgevallen": [{"bestand": "tools/tests/test_voorbeeld700.py", "maker": "test engineer"}],
    }


class VingerafdrukOverzicht(unittest.TestCase):

    def test_given_valid_link_when_fingerprint_requested_then_hash_line_overview_and_results(self):
        """TE-8: --vingerafdruk toont de hash, de te plakken regel, per criterium de eisen en de dekking, en de uitslag."""
        # given
        repo = Repo(self, eisen=overzicht_eisen(),
                    bestanden={"tools/tests/test_voorbeeld700.py": OVERZICHT_TESTBESTAND})
        gh = NepGitHub(issues={700: body(criteria=("een", "twee"))}, comments={700: []})
        # when
        code, uit = draai_main(["--vingerafdruk", "--issue", "700", "--map", str(repo.map)], gh)
        # then
        self.assertEqual(code, 0, uit)
        self.assertIn(f"Testgevallen goedgekeurd: {repo.hash()}", uit.splitlines())
        self.assertTrue(heeft_regel(uit, "AC-1", "BE-1 (Must)", "2 testgevallen"), uit)
        self.assertTrue(heeft_regel(uit, "AC-2", "BE-2 (Should)", "3 testgevallen"), uit)
        self.assertTrue(heeft_regel(uit, "tools/tests/test_voorbeeld700.py", "gefaald"), uit)

    def test_given_green_files_when_fingerprint_requested_then_result_reads_passed(self):
        """TE-8: een groen testbestand staat in het overzicht als geslaagd."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: []})
        # when
        code, uit = draai_main(["--vingerafdruk", "--issue", "700", "--map", str(repo.map)], gh)
        # then
        self.assertEqual(code, 0, uit)
        self.assertTrue(heeft_regel(uit, "tools/tests/test_voorbeeld700.py", "geslaagd"), uit)
        self.assertFalse(heeft_regel(uit, "tools/tests/test_voorbeeld700.py", "gefaald"), uit)

    def test_given_issue_without_link_when_fingerprint_requested_then_exit_one(self):
        """TE-8: zonder koppeling is er geen vingerafdruk; de melding noemt het issue en stap 1."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: "Geen regel."}, comments={700: []})
        # when
        code, uit = draai_main(["--vingerafdruk", "--issue", "700", "--map", str(repo.map)], gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)


class OphalenVanGitHub(unittest.TestCase):

    def test_given_comments_over_several_pages_when_checked_then_fetched_with_paginate(self):
        """TE-14: de comments komen over alle pagina's, met `--paginate`."""
        # given
        repo = Repo(self)
        oud = [comment(f"Opmerking {i}.", i, login="lezer") for i in range(1, 6)]
        nieuw = akkoord(repo.hash(), begin=10)
        gh = NepGitHub(issues={700: body()}, comments={700: oud + nieuw})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 0, uit)
        aanroepen = [c for c in gh.gevraagd if any(re.search(r"issues/700/comments", t) for t in c)]
        self.assertTrue(aanroepen)
        self.assertTrue(all("--paginate" in c for c in aanroepen), aanroepen)

    def test_given_reviewer_with_read_access_only_when_checked_then_exit_one(self):
        """TE-14: de schrijfrechten komen uit GitHub; een lezer telt niet als tegenlezer."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())}, rollen={"agent1": "read"})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "tegenlezing"), uit)
        self.assertTrue(any(re.search(r"collaborators/agent1/permission", t) for c in gh.gevraagd for t in c))

    def test_given_runner_mode_when_called_then_verbose_result_per_test(self):
        """TE-13: `--draai-testbestand <pad>` draait het bestand en meldt per test de uitslag."""
        # given
        repo = Repo(self)
        # when
        code, uit = echt([sys.executable, "-I", str(SCRIPT), "--draai-testbestand", "tools/tests/test_voorbeeld700.py"],
                         repo.map)
        # then
        self.assertEqual(code, 0, uit)
        self.assertIn("test_given_two_when_added_then_four", uit)
        self.assertRegex(uit, r"Ran 1 test")

    def test_given_approver_without_access_when_checked_then_no_approval(self):
        """TE-14: een goedkeurder die GitHub niet als medewerker kent, telt niet."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())}, rollen={"teamlid": "none"})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "geen goedkeuring"), uit)

    def test_given_maintain_and_admin_roles_when_checked_then_they_count_as_write_access(self):
        """TE-14: admin, maintain en write tellen als schrijfrechten."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())},
                       rollen={"agent0": "maintain", "agent1": "admin", "teamlid": "write"})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 0, uit)


class CriteriaTegenIssuetekst(unittest.TestCase):

    def test_given_issue_with_three_criteria_and_file_with_two_when_checked_then_exit_one(self):
        """TE-43: drie criteria in het issue en twee in het eisenbestand geven exitcode 1 met het issue en stap 1."""
        # given
        eisen = overzicht_eisen()
        repo = Repo(self, eisen=eisen, bestanden={"tools/tests/test_voorbeeld700.py": bestand_met('''
            def test_a(self):
                """TE-1: a."""
                self.assertTrue(True)

            def test_b(self):
                """TE-2: b."""
                self.assertTrue(True)
            ''')})
        gh = NepGitHub(issues={700: body(criteria=("een", "twee", "drie"))}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)

    def test_given_matching_first_lines_with_markdown_and_other_whitespace_when_checked_then_exit_zero(self):
        """TE-43: alleen de eerste regel telt, zonder markdown en met samengevoegde witruimte."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body(criteria=("**Een**  criterium voor `de poort`.",))},
                       comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 0, uit)

    def test_given_lines_after_the_first_differ_when_checked_then_they_do_not_count(self):
        """TE-43: de regels na de eerste, zoals het testgeval, tellen niet mee."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body(criteria=("Een criterium voor de poort.\n   Gegeven x, wanneer y, dan z.",))},
                       comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 0, uit)

    def test_given_text_only_on_a_continuation_line_when_checked_then_exit_one(self):
        """TE-43: een eerste regel die alleen samen met de volgende regel klopt, telt als verschil."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body(criteria=("Een criterium voor\n   de poort.",))},
                       comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)

    def test_given_criteria_of_this_issue_when_compared_then_first_lines_equal_the_requirements_file(self):
        """TE-43: `criteria_uit` geeft per punt de eerste regel zonder markdown; de criteria van #613 staan zo in het eisenbestand."""
        # given
        eisen = json.loads((WORTEL / "eisen" / "613-vergrendelde-testgevallen" / "bron" / "eisen.json")
                           .read_text(encoding="utf-8"))
        regels = [f"{i}. {c['tekst']}\n   Gegeven x, wanneer y, dan z." for i, c in enumerate(eisen["criteria"], 1)]
        tekst = "## Story\n\nEisen: eisen/613-vergrendelde-testgevallen/\n\n## Acceptatiecriteria\n\n" + "\n".join(regels)
        # when
        eerste = tg().criteria_uit(tekst)
        # then
        self.assertEqual(eerste, [c["tekst"] for c in eisen["criteria"]])
        self.assertTrue(all(c["tekst"] and "**" not in c["tekst"] and "`" not in c["tekst"]
                            for c in eisen["criteria"]))
        self.assertEqual(tg().criteria_uit("## Acceptatiecriteria\n\n1. **Kop.** Een `x`  y.\n   Gegeven z.\n"), ["Kop. Een x y."])

    def test_given_criterion_text_differs_when_checked_then_exit_one(self):
        """TE-43: een criterium met een andere tekst laat de poort falen."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body(criteria=("Een ander criterium voor de poort.",))},
                       comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)

    def test_given_issue_without_criteria_heading_when_checked_then_exit_one(self):
        """TE-43: een issue zonder kop Acceptatiecriteria heeft nul criteria en verschilt van het eisenbestand."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: "## Story\n\nEisen: eisen/700-voorbeeld/\n"}, comments={700: akkoord(repo.hash())})
        # when
        code, uit = poort(repo, gh)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(heeft_regel(uit, "#700", "stap 1"), uit)


class CommandosVoorTegenlezingEnAkkoord(unittest.TestCase):

    def test_given_abbreviated_long_flag_when_run_then_refused_and_nothing_posted(self):
        """TE-45: een afgekorte lange vlag zoals `--akk` of `--tegen` wordt niet aangenomen."""
        # given
        repo = Repo(self)
        for argv in (["--akk"], ["--a"], ["--tegen", "tester", "--oordeel", "akkoord"], ["--vinger"]):
            gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())[:2]})
            # when
            code, _ = draai_main(argv + ["--issue", "700", "--map", str(repo.map)], gh)
            # then
            with self.subTest(argv=argv):
                self.assertNotEqual(code, 0)
                self.assertEqual(gh.geplaatst, [])

    def test_given_review_command_when_run_then_review_line_with_computed_hash_is_posted(self):
        """TE-39: het commando voor de tegenlezing berekent de hash en plaatst de vaste regel."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: []})
        for rol, oordeel in (("tester", "akkoord"), ("semantiek-specialist", "afgekeurd")):
            # when
            code, uit = draai_main(["--tegenlezing", rol, "--oordeel", oordeel, "--issue", "700",
                                    "--map", str(repo.map)], gh)
            # then
            with self.subTest(rol=rol):
                self.assertEqual(code, 0, uit)
                nummer, tekst = gh.geplaatst[-1]
                self.assertEqual(nummer, 700)
                self.assertIn(f"Tegenlezing eisen, {rol}: {oordeel} {repo.hash()}", tekst.splitlines())

    def test_given_review_command_with_unknown_verdict_when_run_then_nothing_posted(self):
        """TE-39: een ander oordeel dan akkoord of afgekeurd plaatst niets."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: []})
        # when
        code, _ = draai_main(["--tegenlezing", "tester", "--oordeel", "prima", "--issue", "700",
                              "--map", str(repo.map)], gh)
        # then
        self.assertNotEqual(code, 0)
        self.assertEqual(gh.geplaatst, [])

    def test_given_two_valid_reviews_on_current_hash_when_approved_then_approval_line_posted(self):
        """TE-40: met twee geldige tegenlezingen op de huidige hash plaatst het akkoordcommando de goedkeuring."""
        # given
        repo = Repo(self)
        gh = NepGitHub(issues={700: body()}, comments={700: akkoord(repo.hash())[:2]})
        # when
        code, uit = draai_main(["--akkoord", "--issue", "700", "--map", str(repo.map)], gh)
        # then
        self.assertEqual(code, 0, uit)
        [(nummer, tekst)] = gh.geplaatst
        self.assertEqual(nummer, 700)
        self.assertIn(f"Testgevallen goedgekeurd: {repo.hash()}", tekst.splitlines())

    def test_given_reviews_that_do_not_count_when_approved_then_refused_and_nothing_posted(self):
        """TE-40: zonder twee geldige tegenlezingen op de huidige hash weigert het akkoordcommando."""
        # given
        repo = Repo(self)
        h = repo.hash()
        gevallen = {
            "een tegenlezing": akkoord(h, rollen=("tester",))[:1],
            "oude hash": akkoord(H1)[:2],
            "maker als tegenlezer": akkoord(h, rollen=("tester", "architect"))[:2],
            "afgekeurd": [comment(f"Tegenlezing eisen, tester: akkoord {h}", 1, login="agent0"),
                          comment(f"Tegenlezing eisen, schrijfstijl: afgekeurd {h}", 2, login="agent1")],
            "zonder schrijfrechten": akkoord(h)[:2] + [],
        }
        for naam, comments in gevallen.items():
            gh = NepGitHub(issues={700: body()}, comments={700: comments},
                           rollen={"agent1": "read"} if naam == "zonder schrijfrechten" else {})
            # when
            code, uit = draai_main(["--akkoord", "--issue", "700", "--map", str(repo.map)], gh)
            # then
            with self.subTest(geval=naam):
                self.assertEqual(code, 1)
                self.assertEqual(gh.geplaatst, [])
                self.assertIn("tegenlezing", uit.lower())


if __name__ == "__main__":
    unittest.main()
