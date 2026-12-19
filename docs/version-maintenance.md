# Version Maintenance

The primary behavior reference is Minecraft 26.3. Preview support is optional.
Port features to older targets only when the result is useful and the maintenance
cost is acceptable. Moving a line to fixes only, retiring it, or promoting a new
primary line requires a maintainer decision.

Use a target adapter when a shared implementation cannot preserve behavior.
If an independent maintenance line is needed, preserve a known-good baseline
before merging the incompatible change. Record intentional behavior differences
and skipped ports in the PR.

Raise a runtime minimum only when Facet uses behavior the old dependency lacks.
Check the newest-built JAR on the proposed minimum; a downgrade build alone is
not evidence. Report startup, in-world, and resource-reload checks separately.

A release must select affected targets, not every target sharing its version
number. Never replace a published tag to undo a change. Validate the exact
candidate with all destinations disabled before enabling a new publishing path.
