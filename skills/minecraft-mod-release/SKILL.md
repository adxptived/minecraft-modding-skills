---
name: minecraft-mod-release
description: Package, verify or prepare publication of Minecraft Java Edition mod releases. Use for per-version distribution JARs, source archives, hash and metadata verification, Modrinth gallery assets, player changelogs, and release-readiness audits.
---

# Minecraft Mod Release

1. Confirm release version, supported game/loader/Java matrix, artifact formats and requested handoff. Check wrapper flags, Git/working-tree state, local version suffixes, output directories and existing ZIPs. Build using the repo's release entry point or its documented per-target tasks.
2. Inspect each final archive for resolved versions and dependencies, loader metadata, entrypoints, mixin configs and target-specific resources. Check presence of needed translations and exclusion of test classes, dev entrypoints, temporary capture/control hooks, credentials and machine-specific files. Keep required licenses and notices. For ports or bundled upstream code, verify distribution rights and notices against actual source and permissions.
3. Pin SHA-256 for each final JAR and verify the copies in distribution archives, isolated profiles and release manifests. Treat matching filenames as insufficient proof. When one byte changes, revalidate the gates affected by that change and refresh the hashes before using previous runtime evidence.
4. Smoke the packaged artifact at the scope required for the claim. Record game, loader, Java, dependency versions, stage reached and scenario evidence. If the repo has signature, integrity, CI or public release gates, run the relevant gates and report the named failures. Keep a playable build distinct from a verified public release.
5. Package release JARs and requested source separately. Check ZIP integrity and inspect the source archive against the repo's build inputs, wrapper, assets and documentation. List one matching distribution JAR per Minecraft version or verified range. Use release notes that explain player-visible changes and choose the scope and language the user requested.

Read [Release handoff](references/release-handoff.md) for artifact and gallery checks. Publish only when requested or already authorized, then verify the public release entry and actual downloadable artifacts.

Name the runtime behind each CI gate in the handoff. Class loading, dedicated-server gameplay, software-rendered client and target GPU checks establish different claims.
