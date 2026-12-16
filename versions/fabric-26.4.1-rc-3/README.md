# Minecraft 26.4.1 RC3 — Fabric Alpha

This preview runs only on `26.4.1-rc-3`. It uses the Fabric Renderer API
implementation from the stable 26.4 target. It is not part of the default build
or stable release.

Run from the repository root with Java 25:

```sh
./gradlew -PincludeSnapshots=true :versions:fabric-26.4.1-rc-3:build
./gradlew -PincludeSnapshots=true :versions:fabric-26.4.1-rc-3:runClient
```

Install the main JAR from `versions/fabric-26.4.1-rc-3/build/libs/` with
Fabric Loader `0.20.0` or newer and
[Fabric API `0.169.4+26.4.1`](https://modrinth.com/mod/fabric-api/version/KQPTsS3l).
Install Fabric API manually if the launcher does not list it for RC3. Remove
other Facet JARs first. Use a separate test instance or back up the world.

## Preview release

After building, run `python3 scripts/stage-26.4.1-rc-3-preview.py v1.6.6-mc26.4.1-rc-3-preview.1`
to stage and checksum the main JAR without publishing.

A push to `release/26.4.1-rc-3-preview` runs CI with publishing disabled.
After it passes and release is approved, tag the exact validated commit as
`v1.6.6-mc26.4.1-rc-3-preview.1`. The tag workflow publishes a GitHub prerelease
and a Modrinth Alpha. Do not use the stable release script for this preview.
