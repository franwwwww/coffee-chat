"""Run: python3 -m unittest discover tests. Names are invented."""
import contextlib
import io
import os
import stat
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "skills", "coffee-chat", "scripts"))
import chats  # noqa: E402


class Log(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, "log", "chats.csv")
        self.addCleanup(self.dir.cleanup)

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            chats.main(["--file", self.path, *args])
        return out.getvalue().strip()

    def test_due(self):
        self.run_cli("add", "Marta R.", "--role", "analyst")
        self.run_cli("add", "Jonas")
        self.run_cli("next", "marta  r.", "2027-01-15", "thank-you, with the article")
        self.run_cli("next", "Jonas", "2027-01-16", "call")
        self.assertEqual(self.run_cli("due", "--on", "2027-01-14"), "Nothing due.")
        self.assertEqual(self.run_cli("due", "--on", "2027-01-16").splitlines(),
                         ["2027-01-15  Marta R.: thank-you, with the article  LATE", "2027-01-16  Jonas: call"])
        self.run_cli("done", "Marta R.")
        self.assertNotIn("Marta", self.run_cli("due", "--on", "2027-01-16"))

    def test_add_twice_updates(self):
        self.run_cli("add", "Marta R.", "--role", "analyst")
        self.assertEqual(self.run_cli("add", "MARTA R.", "--met", "2027-01-14"), "Updated.")
        rows = chats.load(self.path)
        self.assertEqual((len(rows), rows[0]["role"], rows[0]["met"]), (1, "analyst", "2027-01-14"))

    def test_tree(self):
        for name, via in (("Marta", "Luca"), ("Jonas", "Marta"), ("Ada", "Jonas"), ("Rui", "")):
            self.run_cli("add", name, "--via", via)
        self.assertEqual(self.run_cli("tree").splitlines(), ["Marta (via Luca)", "  Jonas", "    Ada", "Rui"])

    def test_tree_circle_ends(self):
        self.run_cli("add", "A", "--via", "B")
        self.run_cli("add", "B", "--via", "A")
        self.assertEqual(self.run_cli("tree").splitlines(), ["A", "  B"])

    def test_remove_leaves_no_trace(self):
        self.run_cli("add", "Marta")
        self.run_cli("add", "Jonas", "--via", "Marta")
        self.run_cli("remove", "Marta")
        with open(self.path, encoding="utf-8") as f:
            self.assertNotIn("Marta", f.read())

    def test_private_file_and_errors(self):
        self.run_cli("add", "Marta")
        if os.name == "posix":
            self.assertEqual(stat.S_IMODE(os.stat(self.path).st_mode), 0o600)
        with self.assertRaises(SystemExit):
            self.run_cli("done", "Nobody")
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            self.run_cli("next", "Marta", "15/01/2027", "x")


if __name__ == "__main__":
    unittest.main()
