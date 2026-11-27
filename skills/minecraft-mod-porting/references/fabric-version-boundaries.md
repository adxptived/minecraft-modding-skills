# Fabric version and Java boundaries

## 1.21.11 and 26.x

- The 1.21.11 builds from Floatory, Offers+ and EchoSight targeted Java 21 and the obfuscated/remapped line. The tested 26.x targets used Java 25 and the unobfuscated line. Confirm the wrapper, dependencies and runtime for the actual target. A repo may use Java 25 for its daemon and still produce a Java 21 artifact. Verify with the Java 21 runtime when claiming Java 21 support.
- For Fabric porting to 26.1, move old Yarn references to official names, then apply the actual game/API changes. Inspect whether the repo uses separate Loom modes, source sets, or adapter projects. For the unobfuscated target, Fabric documents `net.fabricmc.fabric-loom`, ordinary dependency configurations such as `implementation` and `jar`. Preserve the remapping setup for obfuscated targets. Review mixins after automated mapping migration.
- In a mixed-version release, validate each archive separately. Verify the intended loader, Minecraft and Java constraints, client/common entrypoints, expanded metadata, and platform classes/resources for that row.

## Diagnose the actual JVM

- From the repo root on Windows, run `.\gradlew.bat --version`. Compare the launcher and daemon JVM, project and user Gradle properties, Java toolchains, and the actual launch JVM. A global `org.gradle.java.home` pinned to Java 21 can break configuration for a Java 25 Loom build even when `java -version` shows 25.
- Use the existing project JVM selection when present. For a local diagnostic, explicitly select an installed JDK, or use an isolated Gradle user home when a user-level setting conflicts. Keep machine paths out of committed build logic. When authorized to fix the project's normal build path, consider Gradle Daemon JVM criteria if supported by its wrapper. Verify with the normal invocation and the user's normal Gradle home.
- Use the repository's cached/offline build path when available; on a cache miss retry normal dependency resolution. Preserve the Gradle wrapper. On a mixed Windows/Linux project where the CI wrapper fails with CRLF, inspect `gradlew` and enforce LF in Git if a project correction is needed.
- Py-based direct compilation used by older Tab Highlight and Sekira checkouts can be a project-specific fallback. Report what it actually builds and whether the normal wrapper and production artifact passed.

Primary sources. [Fabric for Minecraft 26.1](https://www.fabricmc.net/2026/03/14/261.html), [Fabric mapping migration](https://docs.fabricmc.net/develop/porting/mappings/), [Gradle Daemon](https://docs.gradle.org/current/userguide/gradle_daemon.html).
