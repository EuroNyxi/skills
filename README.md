# EuroNyxi Skills

Community skill repository for EuroNyxi, the European sovereign AI assistant.

Skills published here can be browsed and installed by EuroNyxi installations via the
skill marketplace. Sideloaded local skills follow the same format.

## Skill format

Each skill is a directory containing a `skill.yml` manifest, a `README.md`, and at
least one instruction file. Model-specific instruction variants are supported.

The complete, normative specification lives in [FORMAT.md](./FORMAT.md). The current
format version is **schema 1**.

## Publishing a skill

1. Create a directory named like your skill `id`.
2. Add a `skill.yml` manifest following [FORMAT.md](./FORMAT.md).
3. Add a `README.md` explaining what the skill does and what it needs.
4. Add your instruction files under `instructions/`.
5. Open a pull request.

## Status

Bootstrap in progress. The skill loader and marketplace integration are being
implemented in the main application
(see [EuroNyxi/laravel-app](https://github.com/EuroNyxi/laravel-app), issues #45, #46, #48, #49).
