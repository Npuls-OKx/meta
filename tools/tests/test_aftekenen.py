"""Testgevallen voor tools/scripts/aftekenen.py (issue #602, criterium 3).

De status `lokale-aftekening` staat alleen op een commit waarop de vaste set controles slaagde.
De tests vervangen git, gh en de controles door een nep-runner die opschrijft wat er gevraagd
wordt, zodat te zien is of de status wel of niet gezet zou worden.
"""

import importlib.util
import pathlib
import unittest

WORTEL = pathlib.Path(__file__).resolve().parent.parent.parent
spec = importlib.util.spec_from_file_location("aftekenen", WORTEL / "tools" / "scripts" / "aftekenen.py")
af = importlib.util.module_from_spec(spec)
spec.loader.exec_module(af)

SHA = "a" * 40


class NepRunner:
    """Antwoordt als een schone, gepushte tak; een controle in `falend` faalt."""

    def __init__(self, falend=(), status="", op_github="  origin/602-kopcontrole", gewijzigd="doc.md\n", gh=0):
        self.falend, self.status, self.op_github, self.gewijzigd, self.gh = set(falend), status, op_github, gewijzigd, gh
        self.gevraagd: list[list[str]] = []
        self.mappen: list[tuple[list[str], object]] = []

    def __call__(self, cmd, cwd=None):
        self.gevraagd.append(cmd)
        self.mappen.append((cmd, cwd))
        if cmd[:2] == ["git", "status"]:
            return 0, self.status
        if cmd[:3] == ["git", "rev-parse", "HEAD"]:
            return 0, SHA
        if cmd[:2] == ["git", "branch"]:
            return 0, self.op_github
        if cmd[:2] == ["git", "worktree"]:
            return 0, ""
        if cmd[:2] == ["git", "merge-base"]:
            return 0, "b" * 40
        if cmd[:2] == ["git", "diff"]:
            return 0, self.gewijzigd
        if cmd[0] == "gh":
            return self.gh, "{}" if self.gh == 0 else "commando niet gevonden: gh"
        naam = next((n for n in ("validate-docs", "kopcontrole", "unittest") if any(n in c for c in cmd)), "")
        return (1, f"{naam} faalde") if naam in self.falend else (0, "")

    def status_gezet(self):
        return [c for c in self.gevraagd if c[0] == "gh"]


def teken(runner, droog=False):
    regels: list[str] = []
    code = af.aftekenen("origin/dev", droog, run=runner, schrijf=regels.append)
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
        self.assertFalse(any("validate-docs" in " ".join(c) for c in runner.gevraagd if c[0] == af.sys.executable))


    def test_given_clean_branch_when_signed_off_then_checks_run_in_a_copy_of_the_commit(self):
        # given
        runner = NepRunner()
        # when
        teken(runner)
        # then
        [toevoegen] = [c for c in runner.gevraagd if c[:3] == ["git", "worktree", "add"]]
        kopie = toevoegen[4]
        self.assertEqual(toevoegen[-1], SHA)
        mappen = {cwd for cmd, cwd in runner.mappen if cmd[0] == af.sys.executable}
        self.assertEqual(mappen, {kopie})
        self.assertIn(["git", "worktree", "remove", "--force", kopie], runner.gevraagd)

    def test_given_failing_check_when_signed_off_then_copy_still_removed(self):
        # given
        runner = NepRunner(falend={"unittest"})
        # when
        teken(runner)
        # then
        self.assertTrue(any(c[:3] == ["git", "worktree", "remove"] for c in runner.gevraagd))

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
