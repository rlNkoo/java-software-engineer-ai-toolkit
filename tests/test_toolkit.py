import io
import sys
import subprocess
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from install import install, STATE
from toolkit import SKILLS, PROVIDERS, PROFILES, LOCK, profile, inventory, render
from validate import links, front


class Installation(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "project"
        self.enterContext(redirect_stdout(io.StringIO()))

    def run_install(self, names=None, provider="codex", **options):
        install(self.root, provider, names or ["ponytail"], **options)

    def test_cli(self):
        script = Path(__file__).resolve().parents[1] / "scripts/install.py"
        command = [sys.executable, "-B", str(script), "--target", str(self.root),
                   "--provider", "copilot", "--profile", "legacy-java"]
        preview = subprocess.run(command + ["--dry-run"], capture_output=True, check=True)
        self.assertIn(b"Preview copilot 7 skills", preview.stdout)
        self.assertFalse(self.root.exists())
        subprocess.run(command, capture_output=True, check=True)
        self.assertTrue((self.root / ".github/skills/ponytail/SKILL.md").exists())

    def test_matrix(self):
        for agent in [*PROVIDERS, "all"]:
            for name in PROFILES:
                with self.subTest(agent=agent, profile=name):
                    target = self.root / agent / name
                    selected = profile(name)
                    install(target, agent, selected)
                    paths = list(target.rglob("SKILL.md"))
                    self.assertCountEqual([p.parent.name for p in paths], selected)
                    folder = PROVIDERS["codex" if agent == "all" else agent]
                    self.assertTrue(all(p.relative_to(target).parts[:2] == (folder, "skills") for p in paths))
                    for key, file in zip(PROVIDERS, (".github/copilot-instructions.md", "AGENTS.md", "CLAUDE.md")):
                        self.assertEqual((target / file).exists(), agent in (key, "all"))
                    self.assertTrue((target / STATE).exists())

    def test_no_dry_run_writes(self):
        self.run_install(dry=True)
        self.assertFalse(self.root.exists())

    def test_no_clobber(self):
        self.root.mkdir()
        file = self.root / "AGENTS.md"
        file.write_bytes(b"team")
        with self.assertRaisesRegex(ValueError, "Unmanaged"):
            self.run_install()
        self.assertEqual(list(self.root.iterdir()), [file])
        self.run_install(keep=True)
        self.assertEqual(file.read_bytes(), b"team")
        self.assertNotIn(file.name, json.loads((self.root / STATE).read_bytes()))

    def test_reinstall_and_edits(self):
        self.run_install()
        file = self.root / "AGENTS.md"
        before = file.stat().st_mtime_ns
        self.run_install()
        self.assertEqual(file.stat().st_mtime_ns, before)
        file.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "Edited"):
            self.run_install(sync=True)
        self.assertEqual(file.read_bytes(), b"changed")

    def test_switch(self):
        self.run_install()
        self.run_install(provider="all")
        with self.assertRaisesRegex(ValueError, "sync"):
            self.run_install(provider="claude")
        self.run_install(provider="claude", sync=True)
        self.run_install(provider="claude")
        self.assertEqual(len(list(self.root.rglob("SKILL.md"))), 1)
        self.assertFalse((self.root / "AGENTS.md").exists())

    def test_communication(self):
        with self.assertRaisesRegex(ValueError, "communication"):
            self.run_install(["caveman", "i-have-adhd"])
        self.run_install(["caveman"])
        self.run_install(["i-have-adhd"], sync=True)
        self.run_install(["i-have-adhd"])
        text = next(self.root.rglob("SKILL.md")).read_text("utf8")
        self.assertNotIn("The reader has ADHD", text)
        self.assertTrue(front(text)["disable-model-invocation"])

    def test_unmanaged_duplicate(self):
        path = self.root / ".github/skills/alias/SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_bytes(b"---\nname: ponytail\n---\n")
        with self.assertRaisesRegex(ValueError, "conflicts"):
            self.run_install()

    def test_untrusted_record(self):
        self.run_install()
        record = self.root / STATE
        record.write_text('{"../unrelated": "0"}')
        with self.assertRaisesRegex(ValueError, "Invalid managed"):
            self.run_install(sync=True)

    def test_link_guard(self):
        from install import checked
        with patch.object(Path, "is_symlink", return_value=True):
            with self.assertRaisesRegex(ValueError, "Linked"):
                checked(self.root, ".agents/skills")

    def test_symlink(self):
        self.root.mkdir()
        try:
            (self.root / ".agents").symlink_to(self.root.parent, target_is_directory=True)
        except OSError:
            self.skipTest("Directory symlinks unavailable")
        with self.assertRaisesRegex(ValueError, "Linked"):
            self.run_install()

    def test_profile_bounds(self):
        self.assertFalse(set(profile("legacy-java")) & {
            "spring-boot-testing", "java-springboot", "spring-security", "java-testcontainers", "java-junit"})
        with self.assertRaises(ValueError):
            render("codex", ["ponytail", "ponytail"])
        with patch.dict(SKILLS, {str(i): {} for i in range(21)}):
            with self.assertRaises(ValueError):
                inventory()

    def test_integrity(self):
        with patch.dict(LOCK["sha256"], {"skills/ponytail/SKILL.md": "0"}):
            with self.assertRaisesRegex(ValueError, "Unreviewed"):
                self.run_install()
        with self.assertRaisesRegex(ValueError, "Broken"):
            links({"SKILL.md": b"[test](missing.md)"})
