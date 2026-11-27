# Minecraft Modding Skills

Seven reusable skills for developing Minecraft Java Edition mods, from debugging gameplay and porting between versions to testing packaged JARs. The workflows focus on Fabric and use the target project's game version, loader, JDK, and existing build and test tools.

## Pick a skill

| Skill | When to use it |
| --- | --- |
| [Development](skills/minecraft-mod-development/SKILL.md) | Implement gameplay, choose hooks and mixins, or debug inventories, configuration, and client/server state. |
| [UI](skills/minecraft-mod-ui/SKILL.md) | Build or review screens and HUDs. Check GUI scaling, clipping, animation, and click or drag behavior. |
| [Porting](skills/minecraft-mod-porting/SKILL.md) | Move between Minecraft versions or loaders. Check Java, Loom, mappings, mixins, and optional integrations. |
| [Headless testing](skills/minecraft-mod-headless/SKILL.md) | Choose between JVM tests, server GameTests, mixin audits, HeadlessMc, and a graphical client on a virtual display for CI. |
| [Runtime testing](skills/minecraft-mod-testing/SKILL.md) | Verify a feature or packaged JAR in an isolated game profile. Includes a Windows process memory recorder. |
| [Profiling](skills/minecraft-mod-profiling/SKILL.md) | Reproduce FPS drops, tick spikes, CPU hotspots, or allocation and memory issues under a repeatable workload. |
| [Release](skills/minecraft-mod-release/SKILL.md) | Verify version-specific JARs, source archives, SHA-256 hashes, and release assets before publication. |

## Use a skill

1. Clone this repository or download its ZIP from GitHub.
2. Copy the entire directory of each skill you want into the skill location configured by your tool. Keep `SKILL.md` alongside any `references/` and `scripts/` directories it uses.
3. Open your mod repository and select the skill by its directory name, such as `minecraft-mod-porting`. You can also open `SKILL.md` directly and use the workflow as a checklist or supply it as task context.

Example requests

- Use `minecraft-mod-porting` to port this Fabric mod to another Minecraft version. Verify each target with its matching Java runtime and loader.
- Use `minecraft-mod-headless` to add a server GameTest for item transfers. Cover full inventories and verify stack counts after a rejected transfer.
- Use `minecraft-mod-profiling` to measure chunk rebuild stutter. Compare baseline and candidate over the same route and record frame times and allocation rates.
- Use `minecraft-mod-release` to check that the JARs in the distribution ZIP match the builds that passed runtime testing.

## Validate changes

Run from the repository root with Python 3.13, the version used in CI.

```sh
python -m pip install PyYAML==6.0.3
python tools/validate_skills.py
```

GitHub Actions runs the same check on pushes and pull requests. It validates skill metadata, local Markdown links, and references to other skills. Minecraft runtime checks are run from the mod repository with its own build tools and fixtures.
