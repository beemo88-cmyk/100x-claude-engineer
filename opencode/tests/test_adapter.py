import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]

class AdapterTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name) / "study with spaces"
        self.project.mkdir()
        self.addCleanup(self.tmp.cleanup)

    def installer(self, action, ok=True):
        result = subprocess.run([sys.executable, "-B", str(HERE/"install.py"), action,
                                 "--project", str(self.project)], capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout+result.stderr)
        return result

    def x(self,*args,ok=True):
        result = subprocess.run([sys.executable,"-B",".opencode/x100-engine/run.py",*args],
                                cwd=self.project, capture_output=True,text=True)
        self.assertEqual(result.returncode == 0,ok,result.stdout+result.stderr)
        return result

    def test_install_and_discovery_layout(self):
        (self.project/"opencode.json").write_text('{}')
        self.installer("install")
        self.installer("install")
        base=self.project/".opencode"
        self.assertEqual(len(list((base/"commands").glob("100x-*.md"))),7)
        self.assertEqual(len(list((base/"skills").glob("100x-*/SKILL.md"))),7)
        self.assertEqual(len(list((base/"agents").glob("100x-*.md"))),2)
        self.assertEqual(len(list((base/"x100-engine/lenses").glob("*.md"))),12)
        self.assertEqual(len(list((base/"x100-engine/playbooks").glob("*.md"))),10)
        for path in (base/"skills").glob("*/SKILL.md"):
            self.assertIn("name: "+path.parent.name,path.read_text())
            self.assertNotIn("CLAUDE_PLUGIN_ROOT",path.read_text())
        self.assertEqual((self.project/"opencode.json").read_text(),'{}')
        self.installer("uninstall")
        self.assertTrue((self.project/"opencode.json").exists())

    def test_collision_no_overwrite(self):
        path=self.project/".opencode/commands/100x-map.md"
        path.parent.mkdir(parents=True)
        path.write_text("mine")
        self.installer("install",False)
        self.assertEqual(path.read_text(),"mine")
        self.assertFalse((self.project/".opencode/x100-engine").exists())

    def test_modified_uninstall_refused(self):
        self.installer("install")
        path=self.project/".opencode/commands/100x-map.md"
        path.write_text("modified")
        self.installer("uninstall",False)
        self.assertEqual(path.read_text(),"modified")
        self.assertTrue((self.project/".opencode/x100-engine/run.py").exists())

    def test_symlink_refused(self):
        outside=Path(self.tmp.name)/"outside"
        outside.mkdir()
        (self.project/".opencode").symlink_to(outside,target_is_directory=True)
        self.installer("install",False)
        self.assertEqual(list(outside.iterdir()),[])

    def test_proof_and_staleness(self):
        self.installer("install")
        file=self.project/"notes.py"
        file.write_text("VALUE = 1\n")
        self.x("map")
        self.assertIn("notes.py", self.x("find", "notes").stdout)
        plan=self.project/".100x/plan.md"
        plan.write_text("## Checks\n- [C1] Correct value\n  run: python3 -B -c 'from notes import VALUE; assert VALUE == 1'\n")
        self.x("plan","start","notes")
        self.x("done",ok=False)
        self.x("check","all",ok=False)
        self.x("check","all","--approved-checks")
        self.x("done")
        file.write_text("VALUE = 2\n")
        self.assertIn("STALE",self.x("status",ok=False).stdout)
        file.write_text("VALUE = 1\n")
        plan.write_text(plan.read_text().replace("Correct value","Different claim"))
        self.assertIn("Plan changed",self.x("done",ok=False).stderr)
        self.installer("uninstall")
        self.assertTrue((self.project/".100x/report.md").exists())
        self.assertTrue(file.exists())

if __name__=="__main__":
    unittest.main()
