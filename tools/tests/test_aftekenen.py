"""Testgevallen voor tools/scripts/aftekenen.py (issue #602 criterium 3, issue #613 criteria 1 t/m 4).

De status `lokale-aftekening` staat alleen op een commit waarop de vaste set controles slaagde.
Sinds #613 is de eerste controle `testgevallen`: de goedgekeurde testgevallen van het issue.
Die controle draait uit een kopie van de basis van de pull request, zodat een branch de poort
niet zelf kan aanpassen. De tests vervangen git, gh en de controles door een nep-runner die
opschrijft wat er gevraagd wordt.
"""

import importlib.util
import json
import pathlib
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("aftekenen", WORTEL / "tools" / "scripts" / "aftekenen.py")
af = importlib.util.module_from_spec(spec)
spec.loader.exec_module(af)

SHA = "a" * 40
BASIS = "c" * 40
CONTROLES = ("testgevallen", "validate-docs", "kopcontrole", "unittest")


class NepRunner:
    """Antwoordt als een schone, gepushte branch met een pull request; een controle in `falend` faalt."""

    def __init__(self, falend=(), status="", op_github="  origin/613-x", gewijzigd="doc.md\n", gh=0,
                 pr=True, poort_op_basis=True):
        self.falend, self.status, self.op_github, self.gewijzigd, self.gh = set(falend), status, op_github, gewijzigd, gh
        self.pr, self.poort_op_basis = pr, poort_op_basis
        self.gevraagd: list[list[str]] = []
        self.mappen: list[tuple[list[str], object]] = []

    def __call__(self, cmd, cwd=None):
        self.gevraagd.append(cmd)
        self.mappen.append((cmd, cwd))
        if cmd[:2] == ["git", "status"]:
            return 0, self.status
        if cmd[:3] == ["git", "rev-parse", "HEAD"]:
            return 0, SHA
        if cmd[:3] == ["git", "rev-parse", "--abbrev-ref"]:
            return 0, "613-x"
        if cmd[:2] == ["git", "branch"]:
            return 0, self.op_github
        if cmd[:2] == ["git", "worktree"]:
            return 0, ""
        if cmd[:2] == ["git", "cat-file"]:
            return (0, "") if self.poort_op_basis else (128, "bestaat niet")
        if cmd[:2] == ["git", "merge-base"]:
            return 0, "b" * 40
        if cmd[:2] == ["git", "diff"]:
            return 0, self.gewijzigd
        if cmd[:3] == ["gh", "pr", "view"]:
            if not self.pr:
                return 1, "no pull requests found for branch \"613-x\""
            return 0, json.dumps({"baseRefOid": BASIS, "headRefName": "613-x"})
        if cmd[:3] == ["gh", "api", "user"]:
            return 0, "teamlid"
        if cmd[0] == "gh":
            return self.gh, "{}" if self.gh == 0 else "commando niet gevonden: gh"
        naam = next((n for n in CONTROLES if any(n in c for c in cmd)), "")
        return (1, f"{naam} faalde") if naam in self.falend else (0, "")

    def status_gezet(self):
        return [c for c in self.gevraagd if c[0] == "gh" and any("statuses" in d for d in c)]

    def controles_gedraaid(self):
        return [c for c in self.gevraagd if c[0] == af.sys.executable]

    def worktrees(self):
        return [c for c in self.gevraagd if c[:3] == ["git", "worktree", "add"]]


def teken(runner, droog=False, poortwijziging=False, tegen="origin/dev"):
    regels: list[str] = []
    code = af.aftekenen(tegen, droog, run=runner, schrijf=regels.append, poortwijziging=poortwijziging)
    return code, regels


class Aftekenen(unittest.TestCase):

    def test_given_all_checks_pass_when_signed_off_then_success_status_with_context(self):
        # given
        runner = NepRunner()
        # when
        code, _ = teken(runner)
        # then
        self.assertEqual(code, 0)
        [gh] = runner.status_gezet()
        self.assertIn(f"repos/{{owner}}/{{repo}}/statuses/{SHA}", gh)
        self.assertIn("state=success", gh)
        self.assertIn("context=lokale-aftekening", gh)

    def test_given_a_failing_check_when_signed_off_then_refused_and_no_status(self):
        # given
        runner = NepRunner(falend={"kopcontrole"})
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertIn("Niet afgetekend: kopcontrole gefaald.", regels)

    def test_given_uncommitted_tracked_changes_when_signed_off_then_refused_and_no_status(self):
        # given
        runner = NepRunner(status=" M doc.md")
        # when
        code, _ = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])

    def test_given_unpushed_commit_when_signed_off_then_refused_and_no_status(self):
        # given
        runner = NepRunner(op_github="")
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertTrue(any("Push eerst" in r for r in regels))

    def test_given_untracked_files_when_status_checked_then_only_tracked_files_count(self):
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        self.assertIn(["git", "status", "--porcelain", "--untracked-files=no"], runner.gevraagd)

    def test_given_dry_run_when_checks_pass_then_no_status(self):
        # given
        runner = NepRunner()
        # when
        code, _ = teken(runner, droog=True)
        # then
        self.assertEqual(code, 0)
        self.assertEqual(runner.status_gezet(), [])

    def test_given_no_changed_markdown_when_signed_off_then_validate_docs_skipped(self):
        # given
        runner = NepRunner(gewijzigd="")
        # when
        teken(runner)
        # then
        self.assertFalse(any("validate-docs" in " ".join(c) for c in runner.controles_gedraaid()))

    def test_given_clean_branch_when_signed_off_then_checks_run_in_a_copy_of_the_commit(self):
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        [kopie_cmd] = [c for c in runner.worktrees() if c[-1] == SHA]
        kopie = kopie_cmd[4]
        mappen = {cwd for cmd, cwd in runner.mappen if cmd[0] == af.sys.executable}
        self.assertEqual(mappen, {kopie})
        self.assertIn(["git", "worktree", "remove", "--force", kopie], runner.gevraagd)

    def test_given_failing_check_when_signed_off_then_copies_still_removed(self):
        # given
        runner = NepRunner(falend={"unittest"})
        # when
        teken(runner)
        # then
        verwijderd = [c for c in runner.gevraagd if c[:3] == ["git", "worktree", "remove"]]
        self.assertEqual(len(verwijderd), len(runner.worktrees()))

    def test_given_gh_missing_when_signing_then_clear_message_and_refused(self):
        # given
        runner = NepRunner(gh=127)
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertTrue(any("status kon niet gezet worden" in r for r in regels))

    def test_given_missing_command_when_run_then_code_127_and_no_traceback(self):
        # given / when
        code, uit = af.run(["bestaat-niet-602"])
        # then
        self.assertEqual(code, 127)
        self.assertIn("niet gevonden", uit)


class Testgevallen(unittest.TestCase):
    """Issue #613: de goedgekeurde testgevallen zijn de eerste controle, en de poort komt van de basis."""

    def test_given_signoff_when_checks_run_then_testgevallen_is_first(self):
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        eerste = runner.controles_gedraaid()[0]
        self.assertTrue(any("testgevallen.py" in d for d in eerste))

    def test_given_testgevallen_fail_when_signed_off_then_refused_and_no_status(self):
        # given
        runner = NepRunner(falend={"testgevallen"})
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertIn("Niet afgetekend: testgevallen gefaald.", regels)

    def test_given_dry_run_when_checks_run_then_testgevallen_also_run(self):
        # given
        runner = NepRunner()
        # when
        teken(runner, droog=True)
        # then
        self.assertTrue(any("testgevallen.py" in d for c in runner.controles_gedraaid() for d in c))

    def test_given_gate_on_base_when_signed_off_then_gate_runs_from_copy_of_pr_base(self):
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        [basis_cmd] = [c for c in runner.worktrees() if c[-1] == BASIS]
        basis_map = basis_cmd[4]
        [poort] = [c for c in runner.controles_gedraaid() if any("testgevallen.py" in d for d in c)]
        self.assertTrue(poort[1].startswith(str(basis_map)))
        self.assertIn(BASIS, poort)

    def test_given_tegen_head_when_signed_off_then_base_still_from_pull_request(self):
        # given
        runner = NepRunner()
        # when
        teken(runner, tegen="HEAD")
        # then
        [poort] = [c for c in runner.controles_gedraaid() if any("testgevallen.py" in d for d in c)]
        self.assertIn(BASIS, poort)
        self.assertNotIn("HEAD", poort)

    def test_given_gate_absent_on_base_when_signed_off_then_branch_version_and_startup_message(self):
        # given
        runner = NepRunner(poort_op_basis=False)
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 0)
        self.assertTrue(any("opstart" in r for r in regels))
        self.assertEqual([c for c in runner.worktrees() if c[-1] == BASIS], [])

    def test_given_no_pull_request_when_signed_off_then_refused(self):
        # given
        runner = NepRunner(pr=False)
        # when
        code, regels = teken(runner)
        # then
        self.assertEqual(code, 1)
        self.assertEqual(runner.status_gezet(), [])
        self.assertTrue(any("geen pull request" in r for r in regels))

    def test_given_gate_change_when_signed_off_by_team_member_then_branch_version_and_marked_status(self):
        # given
        runner = NepRunner()
        # when
        code, _ = teken(runner, poortwijziging=True)
        # then
        self.assertEqual(code, 0)
        [poort] = [c for c in runner.controles_gedraaid() if any("testgevallen.py" in d for d in c)]
        self.assertIn("--poortwijziging", poort)
        [gh] = runner.status_gezet()
        self.assertTrue(any("poortwijziging, afgetekend door teamlid" in d for d in gh))

    def test_given_fingerprint_flag_when_run_then_gate_prints_hash_line_and_result(self):
        # given
        runner = NepRunner()
        regels: list[str] = []
        # when
        code = af.vingerafdruk(run=runner, schrijf=regels.append)
        # then
        self.assertEqual(code, 0)
        [poort] = runner.controles_gedraaid()
        self.assertIn("--vingerafdruk", poort)
        self.assertIn("613-x", poort)


class GeenJobInGithubActions(unittest.TestCase):

    def test_given_workflows_when_read_then_no_job_calls_the_local_checks(self):
        # given
        workflows = list((WORTEL / ".github" / "workflows").glob("*.y*ml"))
        # when
        treffers = [w.name for w in workflows
                    if "kopcontrole" in w.read_text(encoding="utf-8") or "aftekenen.py" in w.read_text(encoding="utf-8")]
        # then
        self.assertEqual(treffers, [])


if __name__ == "__main__":
    unittest.main()
