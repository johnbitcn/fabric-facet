#!/usr/bin/env python3
"""Check committed build pins and the default stable Gradle build outputs."""

import argparse
from pathlib import Path, PurePosixPath
import re
import subprocess
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent.parent
PREVIEW = re.compile(r"-(?:snapshot|pre|rc)-\d+$")
PIN = re.compile(r"\d+(?:\.\d+)*(?:[-.+][A-Za-z0-9]+)*")
PIN_KEY = re.compile(r"(?:loader|loom|minotaur|moddev|minecraft|neo|fabric_api|lifecycle_events)_version(?:_.*)?$")


def check_pins(properties):
    return [f"Pin {key} to an exact version, not {value!r}"
            for key, value in properties.items()
            if (PIN_KEY.fullmatch(key) or key.startswith("modmenu_dependency_"))
            and not PIN.fullmatch(value.rsplit(":", 1)[-1])]


def local_files(paths):
    return [path for path in paths if PurePosixPath(path).name in {"AGENTS.md", "KNOWHOW.md"}
            or PurePosixPath(path).suffix == ".log"]


def packaged_paths(sources):
    for src in sources:
        for subdir in ("java", "resources"):
            for path in (src / subdir).rglob("*"):
                if path.is_file() and (subdir != "java" or path.suffix == ".java"):
                    relative = path.relative_to(src / subdir)
                    yield (relative.with_suffix(".class") if subdir == "java" else relative).as_posix()


def check_stable_build(root, stable, previews, version):
    for preview in previews:
        if list((preview / "build/libs").glob("*.jar")):
            yield f"Default build produced a preview JAR in {preview.relative_to(root)}"
    stable_paths = set(packaged_paths([*(root / "src").iterdir(),
                                      *(src for module in stable for src in (module / "src").glob("*"))]))
    preview_paths = set(packaged_paths(src for module in previews for src in (module / "src").glob("*")))
    preview_only = preview_paths - stable_paths
    for module in stable:
        loader, minecraft = module.name.split("-", 1)
        archive = {"fabric": "Facet-Fabric", "neoforge": "Facet-NeoForge"}[loader]
        jar = module / "build/libs" / f"{archive}-{version}-{minecraft}.jar"
        if not jar.is_file():
            yield f"Missing stable JAR: {jar.relative_to(root)}"
            continue
        with ZipFile(jar) as artifact:
            leaked = preview_only.intersection(artifact.namelist())
            if leaked:
                yield f"Preview-only files in {jar.name}: {', '.join(sorted(leaked))}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stable-build", action="store_true", help="Inspect outputs of a clean default build")
    args = parser.parse_args()
    properties = dict(line.split("=", 1) for line in (ROOT / "gradle.properties").read_text().splitlines()
                      if line and not line.startswith("#"))
    failures = check_pins(properties)
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
    failures.extend(f"Keep local instructions/diagnostics out of Git: {name}" for name in local_files(tracked))
    if args.stable_build:
        modules = [ROOT / "versions" / name for name in re.findall(
            r"(?m)^\s*include 'versions:([^']+)'\s*$", (ROOT / "settings.gradle").read_text())]
        stable = [p for p in modules if not PREVIEW.search(p.name)]
        previews = [p for p in modules if PREVIEW.search(p.name)]
        if not stable:
            failures.append("No stable projects found in settings.gradle")
        failures.extend(check_stable_build(ROOT, stable, previews, properties["mod_version"]))
    if failures:
        parser.exit(1, "\n".join(failures) + "\n")


if __name__ == "__main__":
    main()
