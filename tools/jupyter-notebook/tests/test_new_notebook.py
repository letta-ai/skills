import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class NotebookOutputTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        source = Path(__file__).resolve().parents[1]
        skill = root / "installed-skills" / "jupyter-notebook"
        shutil.copytree(source / "scripts", skill / "scripts")
        shutil.copytree(source / "assets", skill / "assets")
        self.script = skill / "scripts" / "new_notebook.py"
        self.install = skill
        self.project = root / "project"
        self.project.mkdir()

    def scaffold(self, cwd, *args):
        return subprocess.run(
            [sys.executable, str(self.script), "--title", "Sample Notebook", *args],
            cwd=cwd,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_default_output_uses_project_root_from_nested_directory(self):
        (self.project / ".git").mkdir()
        nested = self.project / "analysis"
        nested.mkdir()
        result = self.scaffold(nested)
        self.assertEqual(result.returncode, 0, result.stderr)
        notebook = self.project / "output/jupyter-notebook/sample-notebook.ipynb"
        self.assertTrue(notebook.is_file(), result.stdout)
        self.assertFalse((self.install / "output").exists())
        data = json.loads(notebook.read_text(encoding="utf-8"))
        self.assertEqual(data["cells"][0]["source"][0], "# Experiment: Sample Notebook\n")

    def test_default_output_uses_current_directory_without_git(self):
        result = self.scaffold(self.project, "--kind", "tutorial")
        self.assertEqual(result.returncode, 0, result.stderr)
        notebook = self.project / "output/jupyter-notebook/sample-notebook.ipynb"
        self.assertTrue(notebook.is_file(), result.stdout)
        self.assertFalse((self.install / "output").exists())

    def test_explicit_relative_output_stays_relative_to_current_directory(self):
        result = self.scaffold(self.project, "--out", "notebooks/custom.ipynb")
        self.assertEqual(result.returncode, 0, result.stderr)
        notebook = self.project / "notebooks/custom.ipynb"
        self.assertTrue(notebook.is_file(), result.stdout)
        second = self.scaffold(self.project, "--out", "notebooks/custom.ipynb")
        self.assertNotEqual(second.returncode, 0)
        self.assertIn("Refusing to overwrite", second.stderr)


if __name__ == "__main__":
    unittest.main()
