"""Testgevallen voor tools/scripts/aftekenen.py (issues #602 en #613).

De status `lokale-aftekening` staat alleen op een commit waarop de vaste set controles slaagde.
Sinds #613 is de eerste controle van die set `testgevallen`: de poort op de vergrendelde
testgevallen van elk issue waar de branch bij hoort. De tests vervangen git, gh en de controles
door een nep-runner die opschrijft wat er gevraagd wordt, zodat te zien is wat de aftekening doet.

Interface die deze tests vastleggen:
  main(argv, run=..., schrijf=...) -> int
  vlaggen: --droog, --tegen <ref>, --vingerafdruk, --poortwijziging
  de controle testgevallen draait als `<python> <pad>/tools/scripts/testgevallen.py --issue N ...`
"""

import importlib.util
import json
import pathlib
import re
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("aftekenen", WORTEL / "tools" / "scripts" / "aftekenen.py")
af = importlib.util.module_from_spec(spec)
spec.loader.exec_module(af)

SHA = "a" * 40
BASIS = "c" * 40
AFSPLITS = "b" * 40
PR_URL = "https://github.com/Npuls-OKx/meta/pull/4242"


class NepRunner:
    """Antwoordt als een schone, gepushte branch met een pull request; een controle in `falend` faalt."""

    def __init__(self, falend=(), status="", op_github="  origin/700-x", gewijzigd="doc.md", gh=0,
                 branch="700-x", pr=True, pr_beschrijving="See also #613", gewijzigd_sinds_afsplitsing="doc.md",
                 status_gh=0, login="teamlid-4821", uitvoer_testgevallen="", issueteksten=None, verloop=None, rollen=None):
        self.falend, self.status, self.op_github, self.gewijzigd, self.gh = set(falend), status, op_github, gewijzigd, gh
        self.branch, self.pr, self.pr_beschrijving = branch, pr, pr_beschrijving
        self.sinds = gewijzigd_sinds_afsplitsing
        self.status_gh, self.login, self.uitvoer_testgevallen = status_gh, login, uitvoer_testgevallen
        self.issueteksten = dict(issueteksten or {})
        self.verloop = dict(verloop or {})
        self.rollen = dict(rollen or {})
        self.gevraagd: list[list[str]] = []
        self.mappen: list[tuple[list[str], object]] = []

    def __call__(self, cmd, cwd=None):
        cmd = [str(c) for c in cmd]
        self.gevraagd.append(cmd)
        self.mappen.append((cmd, cwd))
        if cmd[0] == "git":
            return self.git(cmd)
        if cmd[0] == "gh" or cmd[0].endswith("/gh"):
            return self.github(cmd)
        if any(c.endswith("testgevallen.py") for c in cmd):
            if "testgevallen" in self.falend:
                return 1, self.uitvoer_testgevallen or "#700 (stap 1): geen goedkeuring"
            return 0, self.uitvoer_testgevallen
        naam = next((n for n in ("validate-docs", "kopcontrole", "unittest") if any(n in c for c in cmd)), "")
        return (1, f"{naam} faalde") if naam in self.falend else (0, "")

    def git(self, cmd):
        if cmd[1] == "status":
            return 0, self.status
        if "--abbrev-ref" in cmd or "--show-current" in cmd or cmd[1] == "symbolic-ref":
            return 0, self.branch
        if cmd[1:3] == ["rev-parse", "HEAD"]:
            return 0, SHA
        if cmd[1] == "branch":
            return 0, self.op_github
        if cmd[1] == "worktree":
            return 0, ""
        if cmd[1] == "merge-base":
            return 0, AFSPLITS
        if cmd[1] == "diff":
            scheiding = "\0" if "-z" in cmd else "\n"
            if any(c.endswith("*.md") for c in cmd):
                return 0, scheiding.join(p for p in self.gewijzigd.split("\n") if p)
            if any(AFSPLITS in c for c in cmd) or any("..." in c for c in cmd):
                return 0, scheiding.join(p for p in self.sinds.split("\n") if p)
            # Een diff tegen de basis zelf ziet ook wat dev na het afsplitsen veranderde.
            return 0, scheiding.join(["tools/scripts/aftekenen.py", *[p for p in self.sinds.split("\n") if p]])
        return 0, ""

    def github(self, cmd):
        if self.gh:
            return self.gh, "error connecting to api.github.com"
        if "pr" in cmd and "view" in cmd:
            if not self.pr:
                return 1, f'no pull requests found for branch "{self.branch}"'
            return 0, json.dumps({"number": 4242, "url": PR_URL, "body": self.pr_beschrijving,
                                  "baseRefOid": BASIS, "baseRefName": "dev", "headRefName": self.branch,
                                  "headRefOid": SHA})
        if "api" in cmd and any(c == "user" or c.endswith("/user") for c in cmd):
            return 0, self.login if any(c in ("-q", "--jq") for c in cmd) else json.dumps({"login": self.login})
        if "api" in cmd and any("statuses" in c for c in cmd):
            return self.status_gh, "{}" if self.status_gh == 0 else "HTTP 403: Resource not accessible"
        if "issue" in cmd and "comment" in cmd:
            return 0, "https://github.com/Npuls-OKx/meta/issues/700#issuecomment-1"
        regel = " ".join(cmd)
        m = re.search(r"collaborators/([^/\s]+)/permission", regel)
        if m:
            rol = self.rollen.get(m.group(1), "write")
            if rol == "none":
                return 1, "HTTP 404: Not Found"
            return 0, json.dumps({"permission": {"maintain": "write"}.get(rol, rol), "role_name": rol})
        m = re.search(r"issues/(\d+)/comments", regel)
        if m:
            # Pagina's van twee: zonder --paginate alleen de eerste.
            alles = self.verloop.get(int(m.group(1)), [])
            paginas = [alles[i:i + 2] for i in range(0, len(alles), 2)] or [[]]
            if "--paginate" not in cmd:
                return 0, json.dumps(paginas[0])
            return 0, json.dumps(paginas) if "--slurp" in cmd else "".join(json.dumps(p) for p in paginas)
        nummer = None
        if "issue" in cmd and "view" in cmd:
            nummer = int(next(t for t in cmd[cmd.index("view") + 1:] if t.isdigit()))
        m = re.search(r"issues/(\d+)(?:\s|$)", regel)
        if m:
            nummer = int(m.group(1))
        if nummer is not None:
            tekst = self.issueteksten.get(nummer, f"## Story\n\nEisen: eisen/{nummer}-x/\n")
            if any(t in ("-q", "--jq") for t in cmd):
                return 0, tekst
            return 0, json.dumps({"number": nummer, "body": tekst})
        return 0, "{}"

    # -- wat er gevraagd is

    def status_gezet(self):
        return [c for c in self.gevraagd if (c[0] == "gh" or c[0].endswith("/gh")) and any("statuses" in t for t in c)]

    def verloopregels(self):
        """Per issue de tekst van de comment die de aftekening in dat issue zet."""
        uit = {}
        for c in self.gevraagd:
            if (c[0] == "gh" or c[0].endswith("/gh")) and "issue" in c and "comment" in c:
                nummer = int(next(t for t in c[c.index("comment") + 1:] if t.isdigit()))
                uit[nummer] = c[c.index("--body") + 1] if "--body" in c else c[c.index("-b") + 1]
        return uit

    def controles(self):
        """De commando's van de set, in volgorde, met de map waarin ze draaiden."""
        return [(cmd, cwd) for cmd, cwd in self.mappen
                if cmd[0] not in ("git", "gh") and (any(t.endswith(".py") for t in cmd) or "unittest" in cmd)]

    def poortcontroles(self):
        return [(cmd, cwd) for cmd, cwd in self.controles() if any(t.endswith("testgevallen.py") for t in cmd)]

    def worktrees(self):
        """Per ref de map van de worktree-kopie."""
        return {c[-1]: c[-2] for c in self.gevraagd if c[:3] == ["git", "worktree", "add"]}


def teken(runner, *argv):
    regels: list[str] = []
    try:
        code = af.main(list(argv), run=runner, schrijf=regels.append)
    except SystemExit as stop:
        code = stop.code if isinstance(stop.code, int) else 1
    return code, regels


def issues_in(cmd):
    return sorted(int(cmd[i + 1]) for i, t in enumerate(cmd) if t == "--issue")


class Aftekenen(unittest.TestCase):

    def test_given_all_checks_pass_when_signed_off_then_success_status_with_context(self):
        """TE-20: slaagt de hele set, dan zet de aftekening de status `lokale-aftekening` op de commit."""
        # given
        runner = NepRunner()
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 0, regels)
        [gh] = runner.status_gezet()
        self.assertIn(f"repos/{{owner}}/{{repo}}/statuses/{SHA}", gh)
        self.assertIn("state=success", gh)
        self.assertIn("context=lokale-aftekening", gh)

    def test_given_a_failing_check_when_signed_off_then_refused_and_no_status(self):
        """TE-20: faalt een controle, dan geen status."""
        # given
        runner = NepRunner(falend={"kopcontrole"})
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertIn("Niet afgetekend: kopcontrole gefaald.", regels)

    def test_given_uncommitted_tracked_changes_when_signed_off_then_refused_and_no_status(self):
        """TE-20: werk dat niet gecommit is, blokkeert de aftekening."""
        # given
        runner = NepRunner(status=" M doc.md")
        # when
        code, _ = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])

    def test_given_unpushed_commit_when_signed_off_then_refused_and_no_status(self):
        """TE-20: een commit die niet op GitHub staat, krijgt geen status."""
        # given
        runner = NepRunner(op_github="")
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertTrue(any("Push eerst" in r for r in regels))

    def test_given_untracked_files_when_status_checked_then_only_tracked_files_count(self):
        """TE-20: alleen gevolgde bestanden tellen bij de controle op werk dat niet gecommit is."""
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        self.assertIn(["git", "status", "--porcelain", "--untracked-files=no"], runner.gevraagd)

    def test_given_dry_run_when_checks_pass_then_no_status(self):
        """TE-20: de droge aftekening zet nooit een status."""
        # given
        runner = NepRunner()
        # when
        code, regels = teken(runner, "--droog")
        # then
        self.assertEqual(code, 0, regels)
        self.assertEqual(runner.status_gezet(), [])

    def test_given_no_changed_markdown_when_signed_off_then_validate_docs_skipped(self):
        """TE-20: zonder gewijzigde markdown draait validate-docs niet."""
        # given
        runner = NepRunner(gewijzigd="")
        # when
        teken(runner)
        # then
        self.assertFalse(any("validate-docs" in " ".join(c) for c, _ in runner.controles()))

    def test_given_clean_branch_when_signed_off_then_checks_run_in_a_copy_of_the_commit(self):
        """TE-20: de set draait in een worktree-kopie van de commit, en die kopie wordt opgeruimd."""
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        kopie = runner.worktrees()[SHA]
        self.assertEqual({cwd for _, cwd in runner.controles()}, {kopie})
        self.assertIn(["git", "worktree", "remove", "--force", kopie], runner.gevraagd)

    def test_given_failing_check_when_signed_off_then_every_copy_still_removed(self):
        """TE-20: ook na een gefaalde controle verdwijnt elke kopie."""
        # given
        runner = NepRunner(falend={"unittest"})
        # when
        teken(runner)
        # then
        kopieen = set(runner.worktrees().values())
        verwijderd = {c[-1] for c in runner.gevraagd if c[:3] == ["git", "worktree", "remove"]}
        self.assertTrue(kopieen)
        self.assertEqual(kopieen - verwijderd, set())

    def test_given_status_cannot_be_set_when_signing_then_clear_message_and_refused(self):
        """TE-20: lukt het zetten van de status niet, dan is de uitkomst niet afgetekend met de reden."""
        # given
        runner = NepRunner(status_gh=1)
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(any("status kon niet gezet worden" in r for r in regels), regels)

    def test_given_missing_command_when_run_then_code_127_and_no_traceback(self):
        """TE-20: een ontbrekend commando geeft code 127 en een leesbare melding."""
        # given / when
        code, uit = af.run(["bestaat-niet-602"])
        # then
        self.assertEqual(code, 127)
        self.assertIn("niet gevonden", uit)


class Testgevallenstap(unittest.TestCase):

    def test_given_any_flag_combination_when_signed_off_then_testgevallen_is_the_first_check(self):
        """TE-16: de controle testgevallen is de eerste stap van de set, bij elke combinatie van vlaggen."""
        # given
        for argv in ([], ["--droog"], ["--tegen", "origin/main"], ["--droog", "--tegen", "HEAD"], ["--poortwijziging"]):
            runner = NepRunner()
            # when
            teken(runner, *argv)
            # then
            with self.subTest(argv=argv):
                controles = runner.controles()
                self.assertTrue(controles, runner.gevraagd)
                self.assertTrue(any(t.endswith("testgevallen.py") for t in controles[0][0]), controles[0][0])

    def test_given_failing_testgevallen_when_signed_off_then_refused_with_its_output(self):
        """TE-16: faalt de controle testgevallen, dan geen status, en de melding van de controle staat in de uitvoer."""
        # given
        runner = NepRunner(falend={"testgevallen"}, uitvoer_testgevallen="#700 (stap 1): geen goedkeuring 4711")
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertTrue(any("geen goedkeuring 4711" in r for r in regels), regels)
        self.assertTrue(any(r.startswith("Niet afgetekend") and "testgevallen" in r for r in regels), regels)

    def test_given_failing_testgevallen_when_dry_run_then_exit_one(self):
        """TE-16: ook de droge aftekening faalt op de controle testgevallen."""
        # given
        runner = NepRunner(falend={"testgevallen"})
        # when
        code, _ = teken(runner, "--droog")
        # then
        self.assertEqual(code, 1)

    def test_given_branch_and_closing_keywords_when_signed_off_then_every_issue_is_passed(self):
        """TE-4: de aftekening geeft elk issue uit branch en sluitwoorden door aan de controle."""
        # given
        runner = NepRunner(branch="700-x", pr_beschrijving="Closes #8101\nfixes #8102\nSee also #613")
        # when
        teken(runner)
        # then
        [(cmd, _)] = runner.poortcontroles()
        self.assertEqual(issues_in(cmd), [700, 8101, 8102])

    def test_given_dry_run_without_pull_request_when_signed_off_then_branch_only_and_a_notice(self):
        """TE-4: zonder pull request telt bij de droge aftekening alleen de branch, met een melding."""
        # given
        runner = NepRunner(branch="7301-x", pr=False)
        # when
        code, regels = teken(runner, "--droog")
        # then
        [(cmd, _)] = runner.poortcontroles()
        self.assertEqual(issues_in(cmd), [7301])
        self.assertTrue(any("geen pull request" in r.lower() for r in regels), regels)
        self.assertEqual(code, 0, regels)

    def test_given_no_issue_in_branch_or_pull_request_when_signed_off_then_exit_one(self):
        """TE-4: een lege set issues faalt, droog en echt, en de melding zegt dat er geen issue is."""
        # given
        for argv, pr in (([], True), (["--droog"], False)):
            runner = NepRunner(branch="opruimen", pr=pr, pr_beschrijving="Kleine opruiming.")
            # when
            code, regels = teken(runner, *argv)
            # then
            with self.subTest(argv=argv):
                self.assertEqual(code, 1)
                self.assertEqual(runner.status_gezet(), [])
                self.assertTrue(any("geen issue" in r.lower() for r in regels), regels)

    def test_given_real_sign_off_without_pull_request_when_signed_off_then_refused(self):
        """TE-16: de echte aftekening vraagt een pull request, want de basis komt daaruit."""
        # given
        runner = NepRunner(pr=False)
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertTrue(any("geen pull request" in r.lower() for r in regels), regels)

    def test_given_tegen_head_when_real_sign_off_then_base_comes_from_the_pull_request(self):
        """TE-16: bij de echte aftekening komt de basis uit de pull request; `--tegen` telt dan niet."""
        # given
        runner = NepRunner()
        # when
        teken(runner, "--tegen", "HEAD")
        # then
        samenvoegbases = [c for c in runner.gevraagd if c[:2] == ["git", "merge-base"]]
        self.assertTrue(samenvoegbases)
        self.assertTrue(all(BASIS in c for c in samenvoegbases), samenvoegbases)
        [kop] = [c for c, _ in runner.controles() if any("kopcontrole" in t for t in c)]
        self.assertEqual(kop[kop.index("--tegen") + 1], BASIS)

    def test_given_tegen_when_dry_run_then_tegen_counts(self):
        """TE-16: bij de droge aftekening telt `--tegen`."""
        # given
        runner = NepRunner()
        # when
        teken(runner, "--droog", "--tegen", "origin/main")
        # then
        [kop] = [c for c, _ in runner.controles() if any("kopcontrole" in t for t in c)]
        self.assertEqual(kop[kop.index("--tegen") + 1], "origin/main")

    def test_given_real_sign_off_when_signed_off_then_gate_code_runs_from_a_copy_of_the_base(self):
        """TE-16: de controle testgevallen draait met de code uit een kopie van de basis, op de kopie van de commit."""
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        kopieen = runner.worktrees()
        self.assertIn(SHA, kopieen)
        self.assertIn(BASIS, kopieen)
        [(cmd, cwd)] = runner.poortcontroles()
        script = next(t for t in cmd if t.endswith("testgevallen.py"))
        self.assertTrue(script.startswith(str(kopieen[BASIS])), script)
        self.assertEqual(cwd, kopieen[SHA])
        verwijderd = {c[-1] for c in runner.gevraagd if c[:3] == ["git", "worktree", "remove"]}
        self.assertEqual({kopieen[SHA], kopieen[BASIS]} - verwijderd, set())


POORTBESTANDEN = [
    "tools/scripts/aftekenen.py",
    "tools/scripts/testgevallen.py",
    ".agents/hooks/aftekening-poort.py",
    ".agents/hooks/commandopositie.py",
    ".agents/hooks/nieuw-4711.py",
    ".agents/githooks/pre-push",
    ".claude/settings.json",
    ".github/CODEOWNERS",
    ".devcontainer/devcontainer.json",
]


class Poortbestanden(unittest.TestCase):

    def test_given_branch_changes_a_gate_file_when_signed_off_then_refused_with_route(self):
        """TE-17: wijzigt de branch een poortbestand, dan faalt de aftekening met het pad en de route `--poortwijziging`."""
        # given
        for pad in POORTBESTANDEN:
            runner = NepRunner(gewijzigd_sinds_afsplitsing=f"doc.md\n{pad}")
            # when
            code, regels = teken(runner)
            # then
            with self.subTest(pad=pad):
                tekst = "\n".join(regels)
                self.assertEqual(code, 1)
                self.assertEqual(runner.status_gezet(), [])
                self.assertIn("poortbestanden gewijzigd", tekst)
                self.assertIn(pad, tekst)
                self.assertIn("--poortwijziging", tekst)

    def test_given_branch_changes_only_other_files_when_signed_off_then_no_gate_message(self):
        """TE-17: bestanden buiten de poort geven geen melding over poortbestanden."""
        # given
        runner = NepRunner(gewijzigd_sinds_afsplitsing="tools/scripts/kopcontrole.py\ntools/tests/test_x.py\n"
                                                       ".agents/rules/schrijfstijl.md\n.agents/skills/x/SKILL.md")
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 0, regels)
        self.assertFalse(any("poortbestanden" in r for r in regels), regels)

    def test_given_newer_dev_changed_gate_file_when_branch_does_not_then_no_gate_message(self):
        """TE-17: poortbestanden tellen vanaf het afsplitspunt, zodat een nieuwere dev geen melding geeft."""
        # given
        runner = NepRunner(gewijzigd_sinds_afsplitsing="doc.md")
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 0, regels)
        self.assertFalse(any("poortbestanden" in r for r in regels), regels)


class Poortwijziging(unittest.TestCase):

    def test_given_gate_change_when_team_member_signs_with_flag_then_status_names_change_and_login(self):
        """TE-21: `--poortwijziging` tekent een poortwijziging af en noemt poortwijziging en login in de status."""
        # given
        runner = NepRunner(gewijzigd_sinds_afsplitsing=".agents/hooks/aftekening-poort.py", login="teamlid-9137")
        # when
        code, regels = teken(runner, "--poortwijziging")
        # then
        self.assertEqual(code, 0, regels)
        [gh] = runner.status_gezet()
        beschrijving = next(t for t in gh if t.startswith("description="))
        self.assertIn("poortwijziging", beschrijving)
        self.assertIn("teamlid-9137", beschrijving)
        self.assertIn("context=lokale-aftekening", gh)

    def test_given_gate_change_flag_when_signed_off_then_gate_code_comes_from_the_branch(self):
        """TE-21: bij `--poortwijziging` draait de hele set met de versie van de branch."""
        # given
        runner = NepRunner(gewijzigd_sinds_afsplitsing="tools/scripts/testgevallen.py")
        # when
        teken(runner, "--poortwijziging")
        # then
        kopie = runner.worktrees()[SHA]
        [(cmd, cwd)] = runner.poortcontroles()
        script = next(t for t in cmd if t.endswith("testgevallen.py"))
        self.assertTrue(script == "tools/scripts/testgevallen.py" or script.startswith(str(kopie)), script)
        self.assertEqual(cwd, kopie)
        self.assertEqual({map_ for _, map_ in runner.controles()}, {kopie})

    def test_given_gate_change_flag_and_failing_check_when_signed_off_then_no_status(self):
        """TE-21: ook met `--poortwijziging` geen status zolang een controle faalt."""
        # given
        for controle in ("testgevallen", "unittest"):
            runner = NepRunner(falend={controle})
            # when
            code, _ = teken(runner, "--poortwijziging")
            # then
            with self.subTest(controle=controle):
                self.assertEqual(code, 1)
                self.assertEqual(runner.status_gezet(), [])


class AfgekorteVlag(unittest.TestCase):

    def test_given_abbreviated_long_flag_when_run_then_refused_without_status_or_comment(self):
        """TE-45: een afgekorte lange vlag zoals `--poort` of `--p` wordt niet aangenomen."""
        # given
        for argv in (["--poort"], ["--p"], ["--poortwijz"], ["--dro"], ["--vinger"]):
            runner = NepRunner(gewijzigd_sinds_afsplitsing="tools/scripts/testgevallen.py")
            # when
            code, _ = teken(runner, *argv)
            # then
            with self.subTest(argv=argv):
                self.assertNotEqual(code, 0)
                self.assertEqual(runner.status_gezet(), [])
                self.assertEqual(runner.verloopregels(), {})


class VingerafdrukVlag(unittest.TestCase):

    def test_given_fingerprint_flag_when_run_then_output_of_the_check_and_nothing_written(self):
        """TE-9: `--vingerafdruk` toont de uitvoer van testgevallen.py --vingerafdruk en schrijft niets naar GitHub."""
        # given
        runner = NepRunner(branch="700-x", pr_beschrijving="Closes #8101",
                           uitvoer_testgevallen=f"Testgevallen goedgekeurd: {'9' * 64}\nAC-1: BE-1 (Must): 2 testgevallen")
        # when
        code, regels = teken(runner, "--vingerafdruk")
        # then
        self.assertEqual(code, 0, regels)
        [(cmd, _)] = runner.poortcontroles()
        self.assertIn("--vingerafdruk", cmd)
        self.assertEqual(issues_in(cmd), [700, 8101])
        self.assertIn(f"Testgevallen goedgekeurd: {'9' * 64}", "\n".join(regels))
        self.assertEqual(runner.status_gezet(), [])
        self.assertEqual(runner.verloopregels(), {})


def verloopcomment(uitslag, minuut=1, login="teamlid", bewerkt=False):
    gemaakt = f"2026-12-14T10:{minuut:02d}:00Z"
    return {"body": f"## Aftekening\n\nUitslag: {uitslag}\n", "user": {"login": login}, "created_at": gemaakt,
            "updated_at": f"2026-12-14T11:{minuut:02d}:00Z" if bewerkt else gemaakt}


class Verloopregel(unittest.TestCase):

    def test_given_first_green_sign_off_when_finished_then_each_linked_issue_gets_a_line_with_links(self):
        """TE-36: de eerste groene aftekening zet in elk issue met een `Eisen:`-regel een verloopregel met kop, uitslag en links."""
        # given
        runner = NepRunner(branch="700-x", pr_beschrijving="Closes #8101")
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 0, regels)
        verloop = runner.verloopregels()
        self.assertEqual(sorted(verloop), [700, 8101])
        for nummer, tekst in verloop.items():
            with self.subTest(issue=nummer):
                self.assertTrue(tekst.startswith("## Aftekening\n"), tekst)
                self.assertIn("Uitslag: geslaagd", tekst)
                self.assertIn(f"/commit/{SHA}", tekst)
                self.assertIn(PR_URL, tekst)

    def test_given_issue_without_requirements_line_when_finished_then_no_line_there(self):
        """TE-36: een gevonden issue zonder `Eisen:`-regel krijgt geen verloopregel."""
        # given
        runner = NepRunner(falend={"testgevallen"}, branch="700-x", pr_beschrijving="Closes #8101",
                           issueteksten={8101: "## Story\n\nGeen eisenmap.\n"})
        # when
        teken(runner)
        # then
        self.assertEqual(sorted(runner.verloopregels()), [700])

    def test_given_first_red_sign_off_when_finished_then_line_names_first_failed_check_and_step(self):
        """TE-36: de eerste rode aftekening noemt de eerste gefaalde controle en haar flowstap."""
        # given
        runner = NepRunner(falend={"kopcontrole", "unittest"})
        # when
        code, _ = teken(runner)
        # then
        self.assertEqual(code, 1)
        tekst = runner.verloopregels()[700]
        self.assertTrue(tekst.startswith("## Aftekening\n"), tekst)
        self.assertIn("Uitslag: gefaald", tekst)
        self.assertIn("kopcontrole", tekst)
        self.assertNotIn("unittest", tekst)
        self.assertIn("stap 5", tekst)
        self.assertIn(PR_URL, tekst)

    def test_given_red_testgevallen_when_finished_then_line_names_it_with_a_step(self):
        """TE-36: faalt de controle testgevallen, dan noemt de verloopregel die controle en een flowstap."""
        # given
        runner = NepRunner(falend={"testgevallen"})
        # when
        teken(runner)
        # then
        tekst = runner.verloopregels()[700]
        self.assertIn("testgevallen", tekst)
        self.assertRegex(tekst, r"stap \d")

    def test_given_testgevallen_fails_with_step_five_when_finished_then_line_takes_that_step(self):
        """TE-36: de flowstap van `testgevallen` komt uit haar melding, ook als dat `stap 5` is."""
        # given
        for stap in (5, 1):
            runner = NepRunner(falend={"testgevallen"},
                               uitvoer_testgevallen=f"#700 (stap {stap}): tools/tests/test_x.py: test_a mislukt")
            # when
            teken(runner)
            # then
            with self.subTest(stap=stap):
                tekst = runner.verloopregels()[700]
                self.assertIn("testgevallen", tekst)
                self.assertIn(f"stap {stap}", tekst)
                self.assertNotIn(f"stap {6 - stap}", tekst)

    def test_given_previous_line_red_when_red_again_then_no_new_line(self):
        """TE-36: rood na rood is geen overgang en schrijft niets."""
        # given
        runner = NepRunner(falend={"kopcontrole"}, verloop={700: [verloopcomment("geslaagd", 1),
                                                                  verloopcomment("gefaald", 2)]})
        # when
        teken(runner)
        # then
        self.assertEqual(runner.verloopregels(), {})

    def test_given_previous_line_red_when_green_then_green_line(self):
        """TE-36: groen na rood is een overgang."""
        # given
        runner = NepRunner(verloop={700: [verloopcomment("gefaald", 1)]})
        # when
        teken(runner)
        # then
        self.assertIn("Uitslag: geslaagd", runner.verloopregels()[700])

    def test_given_previous_line_green_when_green_again_then_no_new_line(self):
        """TE-36: groen na groen schrijft niets."""
        # given
        runner = NepRunner(verloop={700: [verloopcomment("gefaald", 1), verloopcomment("geslaagd", 2)]})
        # when
        teken(runner)
        # then
        self.assertEqual(runner.verloopregels(), {})

    def test_given_previous_line_green_when_red_then_red_line(self):
        """TE-36: rood na groen is een overgang naar rood."""
        # given
        runner = NepRunner(falend={"unittest"}, verloop={700: [verloopcomment("geslaagd", 1)]})
        # when
        teken(runner)
        # then
        self.assertIn("Uitslag: gefaald", runner.verloopregels()[700])

    def test_given_other_comments_after_last_line_when_signed_off_then_last_line_still_decides(self):
        """TE-36: een gewone comment na de laatste verloopregel verandert de vorige uitslag niet."""
        # given
        gewoon = {"body": "Uitslag: gefaald, zei iemand.", "user": {"login": "lezer"},
                  "created_at": "2026-12-14T10:09:00Z", "updated_at": "2026-12-14T10:09:00Z"}
        runner = NepRunner(verloop={700: [verloopcomment("geslaagd", 1), gewoon]})
        # when
        teken(runner)
        # then
        self.assertEqual(runner.verloopregels(), {})

    def test_given_each_check_outside_testgevallen_fails_first_when_finished_then_step_five(self):
        """TE-36: `validate-docs`, `kopcontrole` en `unittest` horen bij `stap 5`."""
        # given
        for controle in ("validate-docs", "kopcontrole", "unittest"):
            runner = NepRunner(falend={controle})
            # when
            teken(runner)
            # then
            with self.subTest(controle=controle):
                tekst = runner.verloopregels()[700]
                self.assertIn(controle, tekst)
                self.assertIn("stap 5", tekst)

    def test_given_last_green_line_beyond_the_first_page_when_green_again_then_no_new_line(self):
        """TE-36: de vorige verloopregel komt over alle pagina's, met `--paginate`."""
        # given
        gewoon = [{"body": f"Opmerking {i}.", "user": {"login": "lezer"}, "created_at": f"2026-12-14T10:0{i}:00Z",
                   "updated_at": f"2026-12-14T10:0{i}:00Z"} for i in range(2, 5)]
        runner = NepRunner(verloop={700: [verloopcomment("gefaald", 1)] + gewoon + [verloopcomment("geslaagd", 9)]})
        # when
        teken(runner)
        # then
        self.assertEqual(runner.verloopregels(), {})
        ophalen = [c for c in runner.gevraagd if any("issues/700/comments" in t for t in c)]
        self.assertTrue(ophalen)
        self.assertTrue(all("--paginate" in c for c in ophalen), ophalen)

    def test_given_last_line_from_outsider_or_edited_when_green_then_it_does_not_count(self):
        """TE-36: een verloopregel van een login zonder schrijfrechten of in een bewerkte comment telt niet als vorige."""
        # given
        gevallen = {
            "zonder schrijfrechten": ([verloopcomment("gefaald", 1), verloopcomment("geslaagd", 2, login="vreemde")],
                                      {"vreemde": "read"}),
            "geen medewerker": ([verloopcomment("gefaald", 1), verloopcomment("geslaagd", 2, login="vreemde")],
                                {"vreemde": "none"}),
            "bewerkt": ([verloopcomment("gefaald", 1), verloopcomment("geslaagd", 2, bewerkt=True)], {}),
        }
        for naam, (verloop, rollen) in gevallen.items():
            runner = NepRunner(verloop={700: verloop}, rollen=rollen)
            # when
            teken(runner)
            # then
            with self.subTest(geval=naam):
                self.assertIn("Uitslag: geslaagd", runner.verloopregels().get(700, ""))

    def test_given_dry_run_when_finished_then_no_line_written(self):
        """TE-36: de droge aftekening schrijft niets in een issue."""
        # given
        for falend in ((), ("kopcontrole",)):
            runner = NepRunner(falend=set(falend))
            # when
            teken(runner, "--droog")
            # then
            with self.subTest(falend=falend):
                self.assertEqual(runner.verloopregels(), {})


class GeenJobInGithubActions(unittest.TestCase):

    def test_given_workflows_when_read_then_no_job_calls_the_local_checks(self):
        """TE-20: alleen de lokale aftekening zet de status; geen workflow draait haar controles."""
        # given
        workflows = list((WORTEL / ".github" / "workflows").glob("*.y*ml"))
        # when
        treffers = [w.name for w in workflows
                    if re.search(r"kopcontrole|aftekenen\.py|testgevallen\.py", w.read_text(encoding="utf-8"))]
        # then
        self.assertEqual(treffers, [])


if __name__ == "__main__":
    unittest.main()
