import io
import sys
import subprocess
import shutil
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from install import install
from toolkit import ROOT, MANDATORY, SKILLS, PROVIDERS, PROFILES, LOCK, profile, inventory, render
from validate import links, front


class Installation(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "project"
        self.enterContext(redirect_stdout(io.StringIO()))

    def run_install(self, names=None, provider="codex", **options):
        install(self.root, provider, names or MANDATORY, **options)

    def test_cli(self):
        script = Path(__file__).resolve().parents[1] / "scripts/install.py"
        command = [sys.executable, "-B", str(script), "--target", str(self.root),
                   "--provider", "copilot", "--profile", "legacy-java"]
        preview = subprocess.run(command + ["--dry-run"], capture_output=True, check=True)
        self.assertIn(b"Preview copilot 9 skills", preview.stdout)
        self.assertFalse(self.root.exists())
        subprocess.run(command, capture_output=True, check=True)
        self.assertTrue((self.root / ".github/skills/ponytail/SKILL.md").exists())

    def test_matrix(self):
        for agent, folder in PROVIDERS.items():
            for name in (*PROFILES, "full"):
                with self.subTest(agent=agent, profile=name):
                    target = self.root / agent / name
                    selected = list(SKILLS) if name == "full" else profile(name)
                    install(target, agent, selected)
                    paths = list(target.rglob("SKILL.md"))
                    self.assertCountEqual([p.parent.name for p in paths], selected)
                    self.assertTrue(MANDATORY <= set(selected))
                    self.assertTrue(all(p.relative_to(target).parts[:2] == (folder, "skills") for p in paths))
                    self.assertEqual(self.files(target), render(agent, selected))

    @staticmethod
    def files(root):
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}

    def test_copy_into_project(self):
        for agent, folder in PROVIDERS.items():
            with self.subTest(agent=agent):
                target = self.root / agent
                target.mkdir(parents=True)
                (target / "pom.xml").write_bytes(b"<project/>")
                source = ROOT / "dist" / agent
                self.assertFalse(any(p.is_symlink() for p in source.rglob("*")))
                shutil.copytree(source, target, dirs_exist_ok=True)
                copied = self.files(target)
                self.assertEqual(copied.pop("pom.xml"), b"<project/>")
                links(copied)
                self.assertEqual(copied, render(agent, SKILLS))
                self.assertEqual(self.files(target / folder / "skills"), self.files(ROOT / "skills"))
                self.assertEqual(self.files(target / folder / "toolkit/licenses"), self.files(ROOT / "licenses"))
                self.assertEqual(sum(f.endswith("/SKILL.md") for f in copied), 18)
                self.assertIn({"copilot": ".github/copilot-instructions.md",
                               "codex": "AGENTS.md", "claude": "CLAUDE.md"}[agent], copied)
                install(target, agent, SKILLS)

    def test_no_dry_run_writes(self):
        self.run_install(dry=True)
        self.assertFalse(self.root.exists())

    def test_no_clobber(self):
        self.root.mkdir()
        file = self.root / "AGENTS.md"
        file.write_bytes(b"team")
        with self.assertRaisesRegex(ValueError, "Conflict"):
            self.run_install()
        self.assertEqual(list(self.root.iterdir()), [file])
        self.run_install(keep=True)
        self.assertEqual(file.read_bytes(), b"team")

    def test_reinstall_and_edits(self):
        self.run_install()
        file = self.root / "AGENTS.md"
        before = file.stat().st_mtime_ns
        self.run_install()
        self.assertEqual(file.stat().st_mtime_ns, before)
        file.write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "Conflict"):
            self.run_install()
        self.assertEqual(file.read_bytes(), b"changed")

    def test_second_provider_refused(self):
        self.run_install()
        before = self.files(self.root)
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.run_install(provider="claude")
        self.assertEqual(before, self.files(self.root))

    def test_communication(self):
        self.run_install()
        for name in MANDATORY:
            path = Path("skills") / name / "SKILL.md"
            self.assertEqual((self.root / ".agents" / path).read_bytes(), (ROOT / path).read_bytes())
        text = (self.root / ".agents/skills/i-have-adhd/SKILL.md").read_text("utf8")
        self.assertTrue(front(text)["disable-model-invocation"])

    def test_unmanaged_duplicate(self):
        path = self.root / ".github/skills/alias/SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_bytes(b"---\nname: ponytail\n---\n")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            self.run_install()

    def test_late_conflict_prevents_partial_copy(self):
        p = self.root / ".agents/toolkit/review.md"
        p.parent.mkdir(parents=True)
        p.write_bytes(b"custom review")
        before = self.files(self.root)
        with self.assertRaisesRegex(ValueError, "Conflict"):
            self.run_install()
        self.assertEqual(before, self.files(self.root))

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
            render("codex", [*MANDATORY, "ponytail"])
        with patch.dict(SKILLS, {str(i): {} for i in range(21)}):
            with self.assertRaises(ValueError):
                inventory()

    def test_integrity(self):
        with patch.dict(LOCK["sha256"], {"skills/ponytail/SKILL.md": "0"}):
            with self.assertRaisesRegex(ValueError, "Unreviewed"):
                self.run_install()
        with self.assertRaisesRegex(ValueError, "Broken"):
            links({"SKILL.md": b"[test](missing.md)"})
