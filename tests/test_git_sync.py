import unittest
import os
from engine.git_sync import create_project_documentation, generate_repository_manifest

class TestGitSync(unittest.TestCase):
    def test_create_and_generate_manifest(self):
        base_dir = "/working_dir/c_dc654a0cd942cbf6"
        create_project_documentation(base_dir)
        manifest = generate_repository_manifest(base_dir)
        
        self.assertTrue(manifest["has_readme"])
        self.assertTrue(manifest["has_requirements"])
        self.assertGreaterEqual(manifest["engine_modules_count"], 8)
        self.assertTrue(manifest["ready_for_git_export"])

if __name__ == "__main__":
    unittest.main()
