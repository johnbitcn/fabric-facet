# Minecraft 26.4.1 — Fabric

This stable target shares the renderer, resources and tests with
[Fabric 26.4](../fabric-26.4/src/). It produces a separate JAR for Minecraft
26.4.1 only.

Run from the repository root with Java 25:

```sh
./gradlew :versions:fabric-26.4.1:build
./gradlew :versions:fabric-26.4.1:runClient
```

Install the main JAR from `versions/fabric-26.4.1/build/libs/` with Fabric Loader
`0.20.0` or newer and a compatible Fabric API (`0.169.5+26.4.1` or newer).
Mod Menu is optional. Remove any other Facet JAR before installing.
