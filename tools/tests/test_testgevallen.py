"""Testgevallen voor tools/scripts/testgevallen.py (issue #613, criteria 1, 2 en 3).

De module legt de koppeling tussen een issue en zijn testgevallen vast en toetst haar:
welk issue hoort bij de branch, welke testbestanden noemt het, heeft een teamlid precies
die set goedgekeurd, en slagen die bestanden echt. GitHub en het draaien van een bestand
zijn vervangen door nepfuncties, zodat de suite zonder netwerk draait.
"""

import importlib.util
import pathlib
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("testgevallen", WORTEL / "tools" / "scripts" / "testgevallen.py")
tg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tg)

PAD_A = "tools/tests/test_alfa.py"
PAD_B = "tools/tests/test_beta.py"
REGEL = f"Testgevallen: {PAD_A}, {PAD_B}"
INHOUD = {PAD_A: b"import unittest\n", PAD_B: b"import unittest\n\n# beta\n"}
GESLAAGD = (0, "test_x (test_alfa.T.test_x) ... ok\n\n----\nRan 1 test in 0.001s\n\nOK\n")


def issuetekst(regel=REGEL):
    return f"## Story\n\nAls opdrachtgever wil ik iets.\n\n{regel}\n"


def comment(hash_, login="teamlid", aangemaakt="2026-12-14T10:00:00Z", bijgewerkt=None):
    return {
        "body": f"Testgevallen goedgekeurd: {hash_}",
        "user": {"login": login},
        "created_at": aangemaakt,
        "updated_at": bijgewerkt or aangemaakt,
    }


class Nep:
    """Een issue met zijn comments, de bestanden in de kopie, en de uitslag per bestand."""

    def __init__(self, regel=REGEL, inhoud=None, comments=None, schrijvers=("teamlid",), uitslag=None):
        self.body = {700: issuetekst(regel) if regel is not None else issuetekst("")}
        self.inhoud = dict(INHOUD if inhoud is None else inhoud)
        self.schrijvers = set(schrijvers)
        self.uitslag = uitslag or {}
        if comments is None:
            comments = [comment(tg.vingerafdruk(regel, self.inhoud))] if regel else []
        self.comments = {700: comments}
        self.gedraaid: list[str] = []

    def controleer(self, issues=(700,)):
        return tg.controleer(
            list(issues),
            haal_issue=self.body.get,
            haal_comments=lambda n: self.comments.get(n, []),
            schrijfrechten=lambda login: login in self.schrijvers,
            lees=self.inhoud.get,
            draai=self.draai,
        )

    def draai(self, pad):
        self.gedraaid.append(pad)
        return self.uitslag.get(pad, GESLAAGD)


class IssueAfleiden(unittest.TestCase):

    def test_given_numbered_branch_when_derived_then_issue_number(self):
        # given / when
        issues = tg.issues_uit("700-iets", None)
        # then
        self.assertEqual(issues, [700])

    def test_given_unnumbered_branch_and_pr_with_closes_when_derived_then_issue_from_pr(self):
        # given
        body = "Closes #700\n\nTekst."
        # when
        issues = tg.issues_uit("iets", body)
        # then
        self.assertEqual(issues, [700])

    def test_given_branch_number_and_other_closing_words_when_derived_then_union_of_all(self):
        # given
        body = "closes #700\nFixes #701\nRESOLVED #702\nSee also #703"
        # when
        issues = tg.issues_uit("1-iets", body)
        # then
        self.assertEqual(issues, [1, 700, 701, 702])

    def test_given_no_number_anywhere_when_checked_then_message_and_no_pass(self):
        # given / when
        meldingen = tg.controleer([], haal_issue=lambda n: None, haal_comments=lambda n: [],
                                  schrijfrechten=lambda l: True, lees=lambda p: None, draai=lambda p: GESLAAGD)
        # then
        self.assertTrue(meldingen)
        self.assertIn("geen issue", meldingen[0])


class Koppeling(unittest.TestCase):
    """Criterium 1: een issue noemt zijn testgevallen op een vaste regel."""

    def test_given_issue_without_line_when_checked_then_fails_naming_issue_and_step_1(self):
        # given
        nep = Nep(regel=None)
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(meldingen)
        self.assertIn("#700", meldingen[0])
        self.assertIn("stap 1", meldingen[0])

    def test_given_named_file_missing_when_checked_then_fails_with_path(self):
        # given
        inhoud = {PAD_A: INHOUD[PAD_A]}
        nep = Nep(inhoud=inhoud, comments=[comment(tg.vingerafdruk(REGEL, INHOUD))])
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any(PAD_B in m and "ontbreekt" in m for m in meldingen))

    def test_given_path_outside_pattern_when_checked_then_fails(self):
        # given
        regel = "Testgevallen: tools/tests/sub/test_x.py"
        nep = Nep(regel=regel, inhoud={"tools/tests/sub/test_x.py": b"x"})
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any("tools/tests/sub/test_x.py" in m for m in meldingen))

    def test_given_line_in_backticks_when_read_then_paths_found(self):
        # given
        tekst = issuetekst(f"Testgevallen: `{PAD_A}`, `{PAD_B}`")
        # when
        regel, paden = tg.regel_uit(tekst)
        # then
        self.assertEqual(paden, [PAD_A, PAD_B])
        self.assertTrue(regel.startswith("Testgevallen:"))

    def test_given_approved_set_that_passes_when_checked_then_no_messages(self):
        # given
        nep = Nep()
        # when
        meldingen = nep.controleer()
        # then
        self.assertEqual(meldingen, [])
        self.assertEqual(sorted(nep.gedraaid), [PAD_A, PAD_B])


class GeenVrijstelling(unittest.TestCase):
    """Criterium 3: elk issue noemt ten minste een testbestand."""

    def test_given_line_without_file_when_checked_then_fails_like_missing_line(self):
        # given
        nep = Nep(regel="Testgevallen: geen")
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(meldingen)
        self.assertIn("stap 1", meldingen[0])

    def test_given_light_form_line_when_checked_then_fails(self):
        # given
        nep = Nep(regel="Testgevallen: geen (lichte vorm)")
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(meldingen)


class Vingerafdruk(unittest.TestCase):
    """Criterium 2: de hash dekt de regel, de paden en hun inhoud."""

    def test_given_same_input_when_hashed_then_same_sha256(self):
        # given / when
        een, twee = tg.vingerafdruk(REGEL, INHOUD), tg.vingerafdruk(REGEL, dict(INHOUD))
        # then
        self.assertEqual(een, twee)
        self.assertRegex(een, r"^[0-9a-f]{64}$")

    def test_given_crlf_instead_of_lf_when_hashed_then_same_hash(self):
        # given
        crlf = {p: b.replace(b"\n", b"\r\n") for p, b in INHOUD.items()}
        # when / then
        self.assertEqual(tg.vingerafdruk(REGEL, INHOUD), tg.vingerafdruk(REGEL, crlf))

    def test_given_changed_expected_value_when_hashed_then_other_hash(self):
        # given
        gewijzigd = dict(INHOUD, **{PAD_A: b"import unittest\n# 2\n"})
        # when / then
        self.assertNotEqual(tg.vingerafdruk(REGEL, INHOUD), tg.vingerafdruk(REGEL, gewijzigd))

    def test_given_changed_line_when_hashed_then_other_hash(self):
        # given
        andere_regel = f"Testgevallen: {PAD_A}"
        # when / then
        self.assertNotEqual(tg.vingerafdruk(REGEL, INHOUD), tg.vingerafdruk(andere_regel, INHOUD))


class Goedkeuring(unittest.TestCase):
    """Criterium 2: een teamlid met schrijfrechten keurt precies deze set goed."""

    def test_given_test_changed_after_approval_when_checked_then_fails_changed_after_approval(self):
        # given
        nep = Nep()
        nep.inhoud[PAD_A] = b"import unittest\n# verwachte waarde aangepast\n"
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any("testgevallen gewijzigd na akkoord" in m for m in meldingen))

    def test_given_line_changed_after_approval_when_checked_then_fails(self):
        # given
        nep = Nep()
        nep.body[700] = issuetekst(f"Testgevallen: {PAD_A}")
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any("testgevallen gewijzigd na akkoord" in m for m in meldingen))

    def test_given_no_approval_comment_when_checked_then_fails_no_approval(self):
        # given
        nep = Nep(comments=[])
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any("geen goedkeuring" in m for m in meldingen))

    def test_given_approval_by_reader_without_write_access_when_checked_then_fails(self):
        # given
        nep = Nep(schrijvers=())
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any("goedkeuring zonder schrijfrechten" in m for m in meldingen))

    def test_given_edited_approval_comment_when_checked_then_it_does_not_count(self):
        # given
        hash_ = tg.vingerafdruk(REGEL, INHOUD)
        nep = Nep(comments=[comment(hash_, bijgewerkt="2026-12-15T10:00:00Z")])
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any("geen goedkeuring" in m for m in meldingen))

    def test_given_old_approval_and_newer_other_approval_when_checked_then_latest_counts(self):
        # given
        goed = tg.vingerafdruk(REGEL, INHOUD)
        nep = Nep(comments=[
            comment(goed, aangemaakt="2026-12-14T10:00:00Z"),
            comment("0" * 64, aangemaakt="2026-12-14T11:00:00Z"),
        ])
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any("testgevallen gewijzigd na akkoord" in m for m in meldingen))

    def test_given_two_issues_and_one_without_approval_when_checked_then_fails(self):
        # given
        nep = Nep()
        nep.body[701] = issuetekst()
        # when
        meldingen = nep.controleer(issues=(700, 701))
        # then
        self.assertTrue(any("#701" in m for m in meldingen))


class Draaien(unittest.TestCase):
    """Criterium 2: precies de goedgekeurde bestanden draaien, elk apart, en slagen echt."""

    def test_given_file_with_skipped_test_when_checked_then_fails(self):
        # given
        overgeslagen = (0, "Ran 2 tests in 0.001s\n\nOK (skipped=1)\n")
        nep = Nep(uitslag={PAD_A: overgeslagen})
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any(PAD_A in m and "overgeslagen" in m for m in meldingen))

    def test_given_file_without_tests_when_checked_then_fails(self):
        # given
        leeg = (0, "Ran 0 tests in 0.000s\n\nNO TESTS RAN\n")
        nep = Nep(uitslag={PAD_B: leeg})
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any(PAD_B in m for m in meldingen))

    def test_given_failing_file_when_checked_then_fails(self):
        # given
        rood = (1, "Ran 3 tests in 0.002s\n\nFAILED (failures=1)\n")
        nep = Nep(uitslag={PAD_A: rood})
        # when
        meldingen = nep.controleer()
        # then
        self.assertTrue(any(PAD_A in m for m in meldingen))

    def test_given_unapproved_set_when_checked_then_files_not_run(self):
        # given
        nep = Nep(comments=[])
        # when
        nep.controleer()
        # then
        self.assertEqual(nep.gedraaid, [])

    def test_given_a_path_when_run_then_own_process_with_unittest(self):
        # given / when
        cmd = tg.draai_commando(PAD_A)
        # then
        self.assertEqual(cmd[1:], ["-m", "unittest", "-v", PAD_A])


class Poortbestanden(unittest.TestCase):
    """De poort zelf: een branch die haar wijzigt, tekent een teamlid af met --poortwijziging."""

    def test_given_branch_changing_gate_script_when_listed_then_reported(self):
        # given
        namen = ["tools/scripts/testgevallen.py", "docs/x.md"]
        # when / then
        self.assertEqual(tg.poortbestanden(namen), ["tools/scripts/testgevallen.py"])

    def test_given_each_gate_path_when_listed_then_all_reported(self):
        # given
        namen = [
            "tools/scripts/aftekenen.py", "tools/scripts/testgevallen.py",
            ".agents/hooks/aftekening-poort.py", ".agents/githooks/pre-push",
            ".claude/settings.json", ".github/CODEOWNERS", ".devcontainer/devcontainer.json",
        ]
        # when / then
        self.assertEqual(tg.poortbestanden(namen), namen)

    def test_given_branch_without_gate_changes_when_listed_then_empty(self):
        # given / when / then
        self.assertEqual(tg.poortbestanden(["tools/scripts/kopcontrole.py", "tools/tests/test_x.py"]), [])

    def test_given_newer_dev_and_branch_not_touching_gate_when_compared_then_diff_from_fork_point(self):
        # given: dev heeft na het afsplitspunt een nieuwere aftekenen.py; de branch raakt hem niet
        gevraagd = []

        def run(cmd, cwd=None):
            gevraagd.append(cmd)
            if cmd[:2] == ["git", "merge-base"]:
                return 0, "f" * 40
            if cmd[:2] == ["git", "diff"]:
                # alleen een diff vanaf het afsplitspunt laat de wijziging op dev buiten beeld
                return 0, "" if "f" * 40 in cmd else "tools/scripts/aftekenen.py\n"
            return 0, ""
        # when
        gewijzigd = tg.gewijzigde_poortbestanden("c" * 40, run)
        # then
        self.assertEqual(gewijzigd, [])
        self.assertIn(["git", "merge-base", "c" * 40, "HEAD"], gevraagd)


if __name__ == "__main__":
    unittest.main()
