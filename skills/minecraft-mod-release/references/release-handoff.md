# Release handoff

## Match the evidence to the files

- Start from an identified revision or working tree. List per target the source output, packaged path, exact Minecraft range in loader metadata, Java, SHA-256, tests and runtime status. For version ranges report metadata claims and game patches actually run separately.
- On Windows use `Get-FileHash -Algorithm SHA256 -LiteralPath <jar>` on each source and staged copy. Extract distribution archives into a disposable directory and check hashes inside them. Recent Floatory audits found older ZIPs containing different classes, translations and mixin configs under the same version filename.
- Argon's release check exposed a stale hash manifest for a newer build. Trace mismatches back to the build and manifest inputs. Regenerate evidence for the final file before changing a public release assertion.
- If source is requested, make sure the archive includes every required source set, wrapper files, assets, licenses and build configuration. Exclude generated caches, test saves, logs and local credentials. Use a clean unpacked build when source reproducibility is part of the deliverable.

## Modrinth and player documentation

- Use genuine screenshots from the requested game screens and features. Use a repeatable world, camera, initial resolution and GUI scale. Inspect every delivered PNG for readability, unintended overlays, duplicates, cropped controls and personal account information. Prefer a curated set with feature names. Verify the image count and ZIP contents before reporting delivery.
- For Markdown intended for chat copy/paste, use one fenced Markdown block when the user wants raw syntax. Keep release notes player-facing. Use the complete release inventory when the user asks for the full changelog, and preserve accurate disclosures about client/server requirements and actual network actions.
- Match the public entry to the tested artifact and supported versions. After authorized publication download or inspect the served artifact and verify its identity. Report gallery upload separately from local gallery generation.
