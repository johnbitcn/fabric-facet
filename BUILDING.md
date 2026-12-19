# Building Facet

Use Java 25 and the Gradle 9.9.3 wrapper. Run commands from the repository root.
Use `gradlew.bat` on Windows.
The first build needs network access for dependencies.

```sh
./gradlew projects                         # list the default targets
./gradlew build                            # build and test the stable targets
./gradlew :versions:fabric-26.4.1:build       # build Minecraft 26.4.1 for Fabric
./gradlew :versions:fabric-26.4.1:runClient   # launch its development client
```

Install the main JAR from `versions/<target>/build/libs/`, not the `-sources.jar`.
Minecraft 26.4 and 26.4.1 use separate targets. See the [26.4.1 target](versions/fabric-26.4.1/README.md) for its dependencies.
See [Version Maintenance](docs/version-maintenance.md) for porting decisions and
[Outline A/B Testing](docs/testing-baked-outlines.md) for in-world checks.

## Local diagnostics

On macOS, NeoForge 26.3.0.95 was observed waiting in the SDL early-loading window.
If you reproduce that wait, temporarily set `earlyWindowControl = false` in
`versions/neoforge-26.3/run/config/fml.toml`. Restore it after the check. This is
a development workaround, not proof that default startup works.

## Release entry points

- Stable: use `scripts/release.sh` for a local candidate build. Select affected
  modules in `release-notes/<tag>.targets`. After in-world acceptance and release
  approval, `scripts/release.sh --publish` creates and pushes the release tag.
- Historical previews: use the matching `publish-preview-*.yml` workflow with
  an existing preview tag. Leave all publish options unset to validate; for
  recovery, enable only the failed destination.
- Description only: dispatch `sync-modrinth-description.yml` from the branch
  whose README you intend to publish. The token needs project edit permission
  and `PROJECT_WRITE`.
