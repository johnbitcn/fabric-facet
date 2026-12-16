#!/usr/bin/env python3
"""Validate and stage the built 26.4.1 RC3 Alpha without publishing."""

import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent.parent
MINECRAFT = "26.4.1-rc-3"


def stage(tag):
    match = re.fullmatch(r"v(\d+\.\d+\.\d+)-mc26\.4\.1-rc-3-preview\.(\d+)", tag)
    if not match:
        raise ValueError(f"Invalid RC3 preview tag: {tag}")
    base, number = match.groups()
    properties = dict(line.split("=", 1) for line in (ROOT / "gradle.properties").read_text().splitlines()
                      if line and not line.startswith("#"))
    if properties["mod_version"] != base or properties["minecraft_version_26_4_1_rc_3"] != MINECRAFT:
        raise ValueError("Tag does not match Gradle build versions")

    version = f"{base}-rc3-preview.{number}"
    libs = ROOT / "versions" / f"fabric-{MINECRAFT}" / "build/libs"
    jar = libs / f"Facet-Fabric-{version}-{MINECRAFT}.jar"
    if [path for path in libs.glob("*.jar") if not path.name.endswith("-sources.jar")] != [jar]:
        raise ValueError(f"Expected exactly one main JAR: {jar.name}")
    with ZipFile(jar) as archive:
        damaged = archive.testzip()
        if damaged is not None:
            raise ValueError(f"Damaged JAR entry: {damaged}")
        metadata = json.loads(archive.read("fabric.mod.json"))
    expected = {
        "minecraft": "26.4.1-rc.3",
        "fabricloader": ">=" + properties["loader_min_version_26_4"],
        "fabric-api": ">=" + properties["fabric_api_version_26_4_1_rc_3"],
        "java": ">=25",
    }
    if metadata["id"] != "facet" or metadata["version"] != version or metadata["depends"] != expected:
        raise ValueError("JAR metadata does not match the RC3 preview")

    notes = ROOT / "release-notes" / f"{tag}.md"
    if not notes.read_text().strip():
        raise ValueError("Preview release notes are empty")
    out = ROOT / "release" / tag
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(jar, out / jar.name)
    shutil.copyfile(notes, out / "RELEASE_NOTES.md")
    digest = hashlib.sha256((out / jar.name).read_bytes()).hexdigest()
    manifest = f"{digest}  {jar.name}\n"
    (out / "SHA256SUMS.txt").write_text(manifest)
    print(manifest, end="")


if __name__ == "__main__":
    stage(sys.argv[1])
