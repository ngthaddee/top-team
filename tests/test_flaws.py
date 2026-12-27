"""Run with: python -m unittest discover tests"""
import contextlib
import io
import json
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "top-team" / "scripts" / "flaws.py"
sys.path.insert(0, str(SCRIPT.parent))
sys.dont_write_bytecode = True
import flaws  # noqa: E402


class Ledger(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ok("init")

    def tearDown(self):
        self.tmp.cleanup()

    def run_(self, *args):
        out, err, code = io.StringIO(), io.StringIO(), 0
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                flaws.main(["--file", str(Path(self.tmp.name) / "team" / "flaws.json"), *args])
            except SystemExit as e:
                code = e.code or 0
        return types.SimpleNamespace(returncode=code, stdout=out.getvalue(), stderr=err.getvalue())

    def ok(self, *args):
        r = self.run_(*args)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout

    def refused(self, *args):
        r = self.run_(*args)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        return r.stderr

    def not_clean(self):
        r = self.run_("gate")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        return r.stdout

    def add(self, severity="major", title="Bug"):
        self.ok("add", "--title", title, "--severity", severity, "--where", "x", "--evidence", "steps", "--by", "enemy-1")

    def look(self, n=1):
        self.ok(*self.looked("analyzer", f"analyzer-{n}"))
        self.ok(*self.looked("enemy", f"enemy-{n}"))

    def looked(self, role, by):
        return "looked", "--role", role, "--by", by, "--covered", "all of it"

    def fix(self, by="fixer-1"):
        self.ok("fixed", "F-01", "--by", by, "--note", "n")

    def check(self, result, by="analyzer-2"):
        return self.ok("check", "F-01", "--by", by, "--result", result, "--note", "n")

    def test_nobody_looked_is_not_clean(self):
        self.assertIn("no examination by an analyzer", self.not_clean())

    def test_clean_needs_both_roles(self):
        self.ok(*self.looked("analyzer", "analyzer-1"))
        self.assertIn("by an enemy", self.not_clean())
        self.ok(*self.looked("enemy", "enemy-1"))
        out = self.ok("gate")
        self.assertIn("CLEAN (round 1)", out)
        self.assertIn("examined by enemy-1 (enemy): all of it", out)

    def test_look_must_say_what_it_covered(self):
        self.assertIn("--covered", self.refused("looked", "--role", "enemy", "--by", "enemy-1"))

    def test_full_loop(self):
        self.look()
        self.add()
        self.assertIn("F-01 is open", self.not_clean())
        self.fix()
        self.assertIn("fixed but not checked", self.not_clean())
        self.assertIn("new round", self.refused("check", "F-01", "--by", "analyzer-2", "--result", "pass", "--note", "n"))
        self.ok("round")
        self.assertIn("closed", self.check("pass"))
        self.assertIn("no examination", self.not_clean())
        self.look(2)
        self.assertIn("CLEAN (round 2)", self.ok("gate"))

    def test_fixer_cannot_check_or_inspect(self):
        self.add()
        self.fix("Sam")
        self.ok("round")
        self.assertIn("cannot check", self.refused("check", "F-01", "--by", " sam", "--result", "pass", "--note", "n"))
        self.assertIn("cannot be", self.refused(*self.looked("analyzer", "Sam")))

    def test_second_failed_check_says_rethink(self):
        self.add()
        self.fix()
        self.ok("round")
        self.assertNotIn("RETHINK", self.check("fail"))
        self.fix()
        self.ok("round")
        self.assertIn("RETHINK", self.check("fail"))

    def test_only_the_user_accepts(self):
        self.add()
        self.look()
        self.assertIn("only the user", self.refused("accept", "F-01", "--reason", "r"))
        self.ok("accept", "F-01", "--reason", "r", "--user-agreed")
        self.assertIn("accepted by the user: F-01", self.ok("gate"))

    def test_polish_is_listed_and_does_not_block(self):
        self.add("polish", "Nicer blue")
        self.look()
        self.assertIn("polish left: F-01 Nicer blue", self.ok("gate"))

    def test_reopen(self):
        self.add()
        self.fix()
        self.ok("round")
        self.check("pass")
        self.ok("reopen", "F-01", "--by", "enemy-2", "--note", "back")
        self.look(2)
        self.assertIn("F-01 is open", self.not_clean())

    def test_asks_user_when_the_third_round_fails(self):
        self.add()
        self.look()
        self.assertNotIn("ASK THE USER", self.not_clean())
        self.ok("round")
        self.assertNotIn("ASK THE USER", self.ok("round"))
        self.assertNotIn("ASK THE USER", self.not_clean())  # nobody has examined round 3 yet
        self.look(3)
        self.assertIn("ASK THE USER before repairing", self.not_clean())
        self.assertIn("ASK THE USER", self.ok("round"))

    def test_several_flaws_at_once_or_none(self):
        for title in ("a", "b", "c"):
            self.add("minor", title)
        self.ok("fixed", "F-01", "F-02", "--by", "fixer-1", "--note", "n")
        self.assertIn("not open", self.refused("fixed", "F-03", "F-01", "--by", "fixer-1", "--note", "n"))
        self.assertIn("F-03 is open", self.not_clean())  # the refused command saved nothing
        self.ok("round")
        self.assertIn("F-02 closed", self.ok("check", "F-01", "F-02", "--by", "analyzer-2", "--result", "pass", "--note", "n"))
        self.look(2)
        self.ok("accept", "F-03", "--reason", "r", "--user-agreed")
        self.assertIn("CLEAN (round 2)", self.ok("gate"))

    def test_flaw_caused_by_a_repair_is_named(self):
        self.add()
        self.refused("add", "--title", "t", "--severity", "minor", "--where", "x", "--evidence", "e", "--by", "enemy-2", "--caused-by", "F-09")
        self.ok("add", "--title", "t", "--severity", "minor", "--where", "x", "--evidence", "e", "--by", "enemy-2", "--caused-by", "f-01")
        self.assertIn("F-02 is open (minor): t [caused by the repair of F-01]", self.not_clean())

    def test_reads_a_ledger_made_by_the_first_version(self):
        path = Path(self.tmp.name) / "team" / "flaws.json"
        old = {"round": 1, "looks": [{"round": 1, "role": r, "by": r} for r in ("analyzer", "enemy")], "flaws": [
            {"id": "F-01", "title": "old", "severity": "polish", "where": "x", "evidence": "e", "found_by": "enemy", "found_in_round": 1,
             "status": "open", "fixers": [], "failed_checks": 0, "history": []}]}
        path.write_text(json.dumps(old), encoding="utf-8")
        self.assertIn("CLEAN (round 1)", self.ok("gate"))

    def test_one_agent_cannot_hold_both_roles(self):
        self.ok(*self.looked("analyzer", "Kim"))
        self.assertIn("different agents", self.refused(*self.looked("enemy", "kim")))

    def test_drop_is_settled_but_stays_visible(self):
        self.add()
        self.look()
        self.ok("drop", "F-01", "--by", "head", "--reason", "same as F-02")
        self.assertIn("dropped: F-01 Bug (same as F-02)", self.ok("gate"))

    def test_fixer_cannot_drop_own_flaw(self):
        self.add()
        self.fix()
        self.refused("drop", "F-01", "--by", "fixer-1", "--reason", "r")

    def test_severity_change_is_shown_at_the_gate(self):
        self.add()
        self.look()
        self.ok("severity", "F-01", "--to", "polish", "--by", "head", "--reason", "taste")
        out = self.ok("gate")
        self.assertIn("polish left: F-01", out)
        self.assertIn("severity major -> polish: F-01 Bug (taste)", out)

    def test_init_never_overwrites(self):
        self.add()
        self.refused("init")
        self.assertIn("F-01", self.ok("list"))

    def test_accents_and_table_characters(self):
        self.add(title="Écran | gelé 🎮\nici")
        # As a real command, with the default path and the real console encoding.
        r = subprocess.run([sys.executable, str(SCRIPT), "list", "--open"], cwd=self.tmp.name, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Écran \\| gelé 🎮 ici", r.stdout.decode("utf-8"))
        data = json.loads((Path(self.tmp.name) / "team" / "flaws.json").read_text(encoding="utf-8"))
        self.assertEqual(data["flaws"][0]["title"], "Écran | gelé 🎮\nici")

    def test_broken_ledger_is_reported(self):
        (Path(self.tmp.name) / "team" / "flaws.json").write_text("{oops", encoding="utf-8")
        self.assertIn("not readable JSON", self.refused("gate"))


if __name__ == "__main__":
    unittest.main()
