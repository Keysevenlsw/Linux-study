from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from scripts.check_preview import inspect_report

class ReportTest(unittest.TestCase):
    def test_versions(self):
        root = Path(__file__).resolve().parents[2]
        for i,term in enumerate("PID start_kernel write sysenter copy_process execve switch_to".split(),1):
            for name in ["generated.md", "human-edited.md"]:
                with self.subTest(version=i, name=name):
                    self.assertEqual(inspect_report(root/f"output/v{i}"/name,term), [])

    def test_missing_image(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)/"case.md"
            p.write_text("PID ![example](lost.png)")
            self.assertEqual(inspect_report(p,"PID"), ["missing image: lost.png"])

    def test_caption_only(self):
        with TemporaryDirectory() as folder:
            p = Path(folder)/"case.md"
            p.write_text("![PID](pic.png)")
            (p.parent/"pic.png").touch()
            self.assertEqual(inspect_report(p,"PID"), ["missing term: PID"])

if __name__ == "__main__":
    unittest.main()
