#!/usr/bin/env python3
import pathlib
import runpy
import tempfile
import unittest
from zipfile import ZipFile

check = runpy.run_path(str(pathlib.Path(__file__).with_name("check-project.py")))


class ProjectCheckTest(unittest.TestCase):
    def test_build_selectors_are_exact_but_may_include_build_metadata(self):
        pins = {"fabric_api_version_rc": "0.168.1+26.4", "neo_version_26_1": "26.1.0.19-beta",
                "modmenu_dependency_rc": "com.terraformersmc:modmenu:21.0.0-beta.1",
                "modrinth_version_type": "release"}
        self.assertFalse(check["check_pins"](pins))
        for selector in ("+", "1.2.+", "latest.release", "[1,2)", ""):
            with self.subTest(selector=selector):
                self.assertEqual(1, len(check["check_pins"]({**pins, "loader_version": selector})))

    def test_only_local_instruction_names_and_logs_are_rejected(self):
        self.assertEqual(["sub/AGENTS.md", "KNOWHOW.md", "run.log"], check["local_files"](
            ["BUILDING.md", "sub/AGENTS.md", "KNOWHOW.md", "run.log", "docs/architecture.md"]))

    def test_stable_build_rejects_missing_and_leaked_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            (root / "src").mkdir()
            stable = root / "versions/fabric-26.3"
            preview = root / "versions/fabric-26.4-rc-1"
            for module in (stable, preview):
                (module / "build/libs").mkdir(parents=True)
            preview_code = preview / "src/client/java/com/facet/Preview.java"
            preview_code.parent.mkdir(parents=True)
            preview_code.touch()
            problems = lambda: list(check["check_stable_build"](root, [stable], [preview], "1.2.3"))
            self.assertIn("Missing stable JAR", problems()[0])
            jar = stable / "build/libs/Facet-Fabric-1.2.3-26.3.jar"
            with ZipFile(jar, "w") as artifact:
                artifact.writestr("com/facet/Preview.class", b"")
            self.assertIn("Preview-only files", problems()[0])
            with ZipFile(jar, "w") as artifact:
                artifact.writestr("com/facet/Stable.class", b"")
            self.assertEqual([], problems())
            (preview / "build/libs/preview.jar").touch()
            self.assertIn("Default build produced a preview JAR", problems()[0])


if __name__ == "__main__":
    unittest.main()
