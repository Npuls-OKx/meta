"""Testgevallen voor tools/scripts/kopcontrole.py (issue #602, criterium 1).

Een kop is een label en geen zin. De controle toetst alleen koppen die op een tak nieuw zijn,
zodat een bestaande zinkop niemand blokkeert. Een onterechte melding leert mensen de uitkomst
te negeren; daarom staan de gevallen die moeten doorgaan er net zo goed in.
"""

import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
SCRIPT = WORTEL / "tools" / "scripts" / "kopcontrole.py"
spec = importlib.util.spec_from_file_location("kopcontrole", SCRIPT)
kc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(kc)


def git(map_, *args):
    subprocess.run(["git", *args], cwd=map_, check=True, capture_output=True, text=True)


class Repo:
    """Een tijdelijke git-repository met een tak dev en een werktak."""

    def __init__(self, bestanden: dict[str, str]):
        self.map = pathlib.Path(tempfile.mkdtemp())
        git(self.map, "init", "-q", "-b", "dev")
        git(self.map, "config", "user.email", "test@voorbeeld.invalid")
        git(self.map, "config", "user.name", "test")
        self.schrijf(bestanden)
        git(self.map, "add", "-A")
        git(self.map, "commit", "-q", "-m", "basis")
        git(self.map, "checkout", "-q", "-b", "werk")

    def schrijf(self, bestanden: dict[str, str]):
        for pad, inhoud in bestanden.items():
            (self.map / pad).parent.mkdir(parents=True, exist_ok=True)
            (self.map / pad).write_text(inhoud, encoding="utf-8")

    def commit(self, bericht="wijziging"):
        git(self.map, "add", "-A")
        git(self.map, "commit", "-q", "-m", bericht)

    def meldingen(self):
        return kc.meldingen_tegen("dev", self.map)


class Kopprobleem(unittest.TestCase):

    def test_given_zo_with_verb_when_checked_then_sentence(self):
        # given
        kop = "Zo lees je een beeld"
        # when
        reden = kc.kopprobleem(kop)
        # then
        self.assertIn("zo", reden)

    def test_given_question_word_when_checked_then_sentence(self):
        # given / when
        reden = kc.kopprobleem("Wat ik van je nodig heb")
        # then
        self.assertEqual(reden, "opent met een vraagwoord")

    def test_given_finite_verb_after_pronoun_when_checked_then_sentence(self):
        # given / when
        reden = kc.kopprobleem("Dit is de opening")
        # then
        self.assertEqual(reden, "opent met een persoonsvorm")

    def test_given_verb_with_subject_after_when_checked_then_sentence(self):
        # given / when
        reden = kc.kopprobleem("Lees je dit eerst")
        # then
        self.assertIn("onderwerp", reden)

    def test_given_numbering_and_markup_when_checked_then_stripped_before_judging(self):
        # given
        kop = "2. **Waarom** `OKx` dit doet"
        # when
        reden = kc.kopprobleem(kop)
        # then
        self.assertEqual(reden, "opent met een vraagwoord")

    def test_given_embedded_clause_when_checked_then_sentence(self):
        # given / when
        reden = kc.kopprobleem("De systemen en wat zij doen")
        # then
        self.assertEqual(reden, "bevat een bijzin")

    def test_given_seven_words_when_checked_then_length_reported(self):
        # given
        kop = "De hoofdplaat als kaart bij het voorbeeld"
        # when
        reden = kc.kopprobleem(kop)
        # then
        self.assertIn("7 woorden", reden)

    def test_given_image_heading_with_step_name_when_checked_then_skipped(self):
        # given: de naam van een processtap uit de regeltabel, met en zonder streepje (#607)
        koppen = ["F4-07 - Planner plant de lesgroepen fijnmazig over alle opleidingen",
                  "F4-07 Planner plant de lesgroepen fijnmazig over alle opleidingen",
                  "**F4-11** Roosteraar roostert de lesgroep met studenten, lokaal en docent"]
        # when
        redenen = [kc.kopprobleem(k) for k in koppen]
        # then
        self.assertEqual(redenen, [None] * 3)

    def test_given_variant_image_heading_when_checked_then_skipped(self):
        # given: een beeld van een variant draagt de letter van zijn vorm (#610)
        koppen = ["F6-C02 - Planningssysteem geeft de vastgestelde groep KD-A aan het roostersysteem",
                  "F4-D01 - Onderwijsontwikkelaar werkt het leeronderdeel fijnmazig uit in de catalogus"]
        # when
        redenen = [kc.kopprobleem(k) for k in koppen]
        # then
        self.assertEqual(redenen, [None] * 2)

    def test_given_eight_words_without_image_code_when_checked_then_still_reported(self):
        # given
        kop = "Planner plant de lesgroepen fijnmazig over alle opleidingen"
        # when
        reden = kc.kopprobleem(kop)
        # then
        self.assertIn("8 woorden", reden)

    def test_given_question_mark_when_checked_then_sentence(self):
        # given
        koppen = ["Is dit klaar?", "Kan een student wisselen?"]
        # when
        redenen = [kc.kopprobleem(k) for k in koppen]
        # then
        self.assertEqual(redenen, ["is een vraag"] * 2)

    def test_given_labels_when_checked_then_no_finding(self):
        # given
        labels = ["Leeswijzer", "Inhoudsopgave", "Besluiten opdrachtgever Opening, 9 december 2026",
                  "[Hoofdplaat](plaat.md)", "Fase 4: plannen en roosteren", "Met je eigen data",
                  "Voor u", "Wanneer-regel", "Wat-als-scenario"]
        # when
        redenen = [kc.kopprobleem(k) for k in labels]
        # then
        self.assertEqual(redenen, [None] * len(labels))

    def test_given_heading_in_code_block_when_listed_then_skipped(self):
        # given
        tekst = "## Leeswijzer\n```\n# Wat in code\n```\n"
        # when
        gevonden = kc.koppen(tekst)
        # then
        self.assertEqual(gevonden, [(1, "Leeswijzer")])


class Tegen(unittest.TestCase):

    def test_given_changed_file_with_new_sentence_heading_when_checked_then_file_line_reason(self):
        # given
        repo = Repo({"doc.md": "# Document\n\n## Leeswijzer\n"})
        repo.schrijf({"doc.md": "# Document\n\n## Leeswijzer\n\n## Zo lees je een beeld\n"})
        # when
        meldingen = repo.meldingen()
        # then
        self.assertEqual(len(meldingen), 1)
        self.assertTrue(meldingen[0].startswith("doc.md:5: kop 'Zo lees je een beeld'"), meldingen)

    def test_given_unchanged_sentence_heading_in_changed_file_when_checked_then_no_finding(self):
        # given
        repo = Repo({"doc.md": "# Document\n\n## Hoe dit werkt\n"})
        repo.schrijf({"doc.md": "# Document\n\n## Hoe dit werkt\n\nNieuwe alinea.\n"})
        # when / then
        self.assertEqual(repo.meldingen(), [])

    def test_given_untouched_file_with_sentence_heading_when_checked_then_no_finding(self):
        # given
        repo = Repo({"oud.md": "## Wat er nu staat\n", "doc.md": "# Document\n"})
        repo.schrijf({"doc.md": "# Document\n\n## Leeswijzer\n"})
        # when / then
        self.assertEqual(repo.meldingen(), [])

    def test_given_new_generated_document_when_checked_then_same_measure(self):
        # given
        repo = Repo({"README.md": "# Repo\n"})
        repo.schrijf({"gegenereerd/doc.md": "# Document\n\n## De systemen en wat zij doen\n"})
        repo.commit()
        # when
        meldingen = repo.meldingen()
        # then
        self.assertEqual(len(meldingen), 1)
        self.assertIn("gegenereerd/doc.md:3", meldingen[0])

    def test_given_moved_file_when_checked_then_compared_with_old_path(self):
        # given
        repo = Repo({"oud/doc.md": "# Document\n\n## Hoe dit werkt\n\n" + "Vaste tekst.\n" * 20})
        (repo.map / "nieuw").mkdir()
        git(repo.map, "mv", "oud/doc.md", "nieuw/doc.md")
        repo.commit("verplaatst")
        # when / then
        self.assertEqual(repo.meldingen(), [])

    def test_given_dev_moved_on_when_checked_then_only_branch_changes_count(self):
        # given: dev wijzigt een kop na het afsplitsen; de tak raakt het bestand ook
        repo = Repo({"doc.md": "# Document\n\n## Leeswijzer\n"})
        repo.schrijf({"doc.md": "# Document\n\n## Leeswijzer\n\nTekst op de tak.\n"})
        repo.commit()
        git(repo.map, "checkout", "-q", "dev")
        repo.schrijf({"ander.md": "## Wat dev toevoegde\n"})
        repo.commit("dev verder")
        git(repo.map, "checkout", "-q", "werk")
        # when / then
        self.assertEqual(repo.meldingen(), [])

    def test_given_path_with_non_ascii_characters_when_checked_then_not_skipped(self):
        # given
        repo = Repo({"README.md": "# Repo\n"})
        repo.schrijf({"twéé.md": "## Waarom dit\n"})
        repo.commit()
        repo.schrijf({"één.md": "## Hoe dit werkt\n"})  # nog niet gevolgd
        # when
        meldingen = sorted(repo.meldingen())
        # then
        self.assertEqual([m.split(":")[0] for m in meldingen], ["twéé.md", "één.md"])

    def test_given_command_line_when_run_then_exit_code_one_on_finding(self):
        # given
        repo = Repo({"doc.md": "# Document\n"})
        repo.schrijf({"doc.md": "# Document\n\n## Waarom dit document\n"})
        # when
        uit = subprocess.run([sys.executable, str(SCRIPT), "--tegen", "dev"], cwd=repo.map,
                             capture_output=True, text=True)
        # then
        self.assertEqual(uit.returncode, 1, uit.stdout + uit.stderr)
        self.assertIn("doc.md:3", uit.stdout)


class Tekst(unittest.TestCase):

    def test_given_text_on_stdin_when_run_then_all_headings_checked(self):
        # given
        tekst = "## Leeswijzer\n\n## Wat ik van je nodig heb\n"
        # when
        uit = subprocess.run([sys.executable, str(SCRIPT), "--tekst", "-"], input=tekst,
                             capture_output=True, text=True)
        # then
        self.assertEqual(uit.returncode, 1)
        self.assertIn("stdin:3", uit.stdout)


if __name__ == "__main__":
    unittest.main()
