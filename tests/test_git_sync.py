import unittest
import os
import tempfile
from pathlib import Path
from engine.git_sync import create_project_documentation, generate_repository_manifest

class TestGitSync(unittest.TestCase):
    def test_create_and_generate_manifest(self):
        with tempfile.TemporaryDirectory() as base_dir:
            root = Path(base_dir)
            engine_dir = root / "engine"
            tests_dir = root / "tests"
            os.makedirs(engine_dir, exist_ok=True)
            os.makedirs(tests_dir, exist_ok=True)

            # Create enough module files to satisfy readiness checks.
            for idx in range(8):
                with open(engine_dir / f"module_{idx}.py", "w") as f:
                    f.write("# engine module\n")

            for idx in range(5):
                with open(tests_dir / f"test_module_{idx}.py", "w") as f:
                    f.write("# test module\n")

            create_project_documentation(str(root))
            manifest = generate_repository_manifest(str(root))
        
            self.assertTrue(manifest["has_readme"])
            self.assertTrue(manifest["has_requirements"])
            self.assertGreaterEqual(manifest["engine_modules_count"], 8)
            self.assertTrue(manifest["ready_for_git_export"])

if __name__ == "__main__":
    unittest.main()
