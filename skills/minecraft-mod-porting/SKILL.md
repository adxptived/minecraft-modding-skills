---
name: minecraft-mod-porting
description: Port Minecraft Java Edition mods across game versions or loaders. Use for Fabric Loom, Gradle and JDK mismatches, mappings and mixin migration, multi-version source sets, and compatibility with Sodium, Iris, JEI, REI or optional mods.
---

# Minecraft Mod Porting

1. Build a target matrix from repo files and published dependency metadata. Record Minecraft and patch, loader, API, Loom/plugin mode, Gradle wrapper, daemon JDK, compile/release target, runtime JDK, source sets and testing profile. Resolve versions from the project's supported lines, official Maven metadata and published compatibility declarations. Inspect exact dependency JARs for disputed ranges and symbols.
2. Build the unchanged baseline where practical. Identify whether the failure is wrapper/JVM configuration, dependency resolution, compile API, packaging, loader resolution, mixin application or behavior. Keep these stages visible in diagnostics.
3. Preserve shared logic. Isolate incompatible APIs in the smallest platform adapter or version-specific source set, following repo structure. Typical split points are HUD graphics, render pipeline, events, networking, resources and registration. Compare against both target sources before creating shims.
4. Review injection targets manually by exact name, method descriptor, owner, call site and injection ordering. Recheck access wideners, metadata, environment, resources and refmaps as appropriate to the target's namespace and toolchain. A successful compile leaves runtime transforms unverified.
5. Verify the changed targets with their real Java and loader. Exercise the changed path in the built JAR, including an absent optional dependency, a supported optional stack and affected incompatibility cases. Keep unsupported combinations explicit. Use `minecraft-mod-testing` for evidence and `minecraft-mod-release` when packaging deliverables.

- For 1.21.11 to 26.x, read [Fabric version and Java boundaries](references/fabric-version-boundaries.md).
- For renderer, recipe-viewer or inventory-toolbar integrations, read [Integration checks](references/integrations.md).
- Use `minecraft-mod-headless` to catch transformation or server-side failures before running graphical acceptance. Retain the exact packaged-client check for the modified behavior.
