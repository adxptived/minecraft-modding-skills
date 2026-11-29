# Minecraft Modding Skills

[![skills.sh installs](https://skills.sh/b/adxptived/minecraft-modding-skills)](https://skills.sh/adxptived/minecraft-modding-skills)

Give your coding assistant a workflow for Minecraft Java Edition modding. Use these skills to fix a broken inventory, port a Fabric mod, measure in-game stutter, or verify the exact JAR you plan to publish.

Each skill tells the assistant what to inspect in your mod project, how to run the relevant checks, and what evidence to report. The examples focus on Fabric. For other loaders, use the equivalent build and test tools for your project.

## Install with skills.sh

[skills.sh](https://skills.sh/) is a directory of reusable skills. Its CLI can install this collection directly from GitHub. You need Node.js 22.20 or newer with `npx`, plus Git. See the [official CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

**For one mod project**, open a terminal in that project's root and run:

```sh
npx skills add adxptived/minecraft-modding-skills
```

When prompted, select the skills you want and the coding assistant you use. Select every skill to install the whole collection.

**For all your projects**, install to your user profile:

```sh
npx skills add adxptived/minecraft-modding-skills -g
```

**For one skill**, pass its ID from the table below. For example, install only the porting workflow:

```sh
npx skills add adxptived/minecraft-modding-skills --skill minecraft-mod-porting
```

Run `npx skills list` to check project installs or `npx skills list -g` to check global installs. To see which skills this repository offers before installing, run `npx skills add adxptived/minecraft-modding-skills --list`.

### Manual installation

Download the [repository ZIP](https://github.com/adxptived/minecraft-modding-skills/archive/refs/heads/main.zip) and extract it. From `skills/`, copy each skill folder you want into the project or user skill directory documented by your assistant. Keep the entire folder together so the relative paths to its references and scripts still work. You can also open any linked `SKILL.md` below and follow it as a checklist.

## Which skill should I use?

| Skill | Reach for it when | What it helps you verify |
| --- | --- | --- |
| [`minecraft-mod-development`](skills/minecraft-mod-development/SKILL.md) | You're adding a mechanic, choosing a mixin, or fixing an inventory, config, or client/server bug. | Which side owns the state, which hook fits the behavior, and what happens on retries, disconnects, or partial item transfers. |
| [`minecraft-mod-ui`](skills/minecraft-mod-ui/SKILL.md) | You're changing a screen, HUD, tooltip, theme, or animation. | Layout at different GUI scales, clipping, and whether clicks and drags match what's drawn on screen. |
| [`minecraft-mod-porting`](skills/minecraft-mod-porting/SKILL.md) | A Minecraft update breaks your build, mappings, mixins, or an optional integration. | The Java, loader, and dependency versions for each target and whether the built JAR loads with them. |
| [`minecraft-mod-headless`](skills/minecraft-mod-headless/SKILL.md) | You need automated checks on a machine without a physical display. | What JVM tests, server GameTests, mixin audits, HeadlessMc, and clients on a virtual display can each verify. |
| [`minecraft-mod-testing`](skills/minecraft-mod-testing/SKILL.md) | You need to see whether a fix or packaged JAR actually works in the game. | The exact mod version loaded, the feature exercised, and the logs or screenshots from an isolated profile. Includes a Windows memory recorder. |
| [`minecraft-mod-screenshots`](skills/minecraft-mod-screenshots/SKILL.md) | You're preparing attractive in-game screenshots for Modrinth, a README, or a showcase. | Which scenes, camera angles and player skins help show the feature, and whether each final PNG captures the intended state. |
| [`minecraft-mod-profiling`](skills/minecraft-mod-profiling/SKILL.md) | Players report stutter, slow ticks, high memory use, or slow startup. | How frame times, ticks, CPU, allocations, or memory change between baseline and candidate under the same workload. |
| [`minecraft-mod-release`](skills/minecraft-mod-release/SKILL.md) | You're preparing version-specific downloads, a source archive, or a Modrinth release. | That the final JARs have the expected metadata and that their SHA-256 hashes match the copies you tested. |

## Use a skill in your project

Open a session from your mod repository and describe what you want to build, fix, or verify. Name the relevant skill from the table. Include the Minecraft version and loader if you know them.

- **Build or fix a feature.** Start with `minecraft-mod-development` for gameplay, menus, inventory, configuration, or client/server behavior. Add `minecraft-mod-ui` when the work involves screens, HUDs, themes, or animation.
- **Choose how to test it.** Use `minecraft-mod-headless` for automated checks you can run without a physical display and `minecraft-mod-testing` to exercise gameplay, UI, audio, or compatibility in the game.
- **Show a feature in game.** Use `minecraft-mod-screenshots` to stage and capture a gallery. For example, request a lead shot of the feature in action, a readable settings shot, and matching before-and-after images.
- **Support more versions and ship.** Use `minecraft-mod-porting` to review version and loader compatibility, `minecraft-mod-testing` to check the built JARs, and `minecraft-mod-release` to verify the downloads and prepare release notes.
- **Investigate performance.** Use `minecraft-mod-profiling` for low FPS, tick delays, slow startup, or high memory use. Ask for a baseline and a repeat of the same workload after any change.
