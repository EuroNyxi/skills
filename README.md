# EuroNyxi Skills

The community skill repository for EuroNyxi, the European sovereign AI assistant.
Skills published here can be browsed and installed from EuroNyxi via the skill
marketplace; sideloaded local skills follow the same format.

## What is a skill?

A skill teaches your EuroNyxi agent a new capability: web search, document
summarization, home automation, anything expressible as instructions. Each skill is
a directory containing a \`skill.yml\` manifest, a \`README.md\`, and one or more
Markdown instruction files. Skills declare their permissions and secrets explicitly;
the EuroNyxi runtime enforces both.

## Documentation

| Document | Content |
|----------|---------|
| [FORMAT.md](./FORMAT.md) | Normative skill format specification (schema 1) — all manifest fields, validation rules, versioning policy |
| [WRITING-SKILLS.md](./WRITING-SKILLS.md) | Practical guide for skill authors: instructions, model variants, permissions, secrets, checklists |
| [example-web-search/](./example-web-search/) | A complete, commented example skill |
| [example-datetime/](./example-datetime/) | Reference skill using the sandboxed shell |

## How skills work in EuroNyxi

1. **Install:** via the marketplace (from this repository) or by sideloading a local
   directory. If the skill declares secrets (e.g. an API key), EuroNyxi asks for them
   during installation and stores them encrypted.
2. **Enable:** skills are enabled per agent configuration, so each agent uses only
   the skills it needs.
3. **Run:** instruction files are injected into the agent's context; requested
   permissions (network, shell, MCP tools) are enforced by the runtime.
4. **Model variants:** skills can ship tuned instructions per model family; the
   variant matching the agent's active model wins.

## Publishing a skill

1. Fork this repository.
2. Create a directory named like your skill \`id\`.
3. Add a \`skill.yml\` manifest following [FORMAT.md](./FORMAT.md) — start from
   [example-web-search](./example-web-search/) if unsure.
4. Add a \`README.md\` and your instruction files (see
   [WRITING-SKILLS.md](./WRITING-SKILLS.md)).
5. Validate locally: \`pip install pyyaml && python3 scripts/validate_skills.py\`
   (CI runs the same validation on every pull request).
6. Open a pull request. Reviews check format validity and least-privilege
   permissions.

## Contributing

See [CONTRIBUTING.md](./CONTRIBUTING.md) for the full workflow.

## License

This repository is licensed under **AGPL-3.0** — see [LICENSE](./LICENSE).
Individual skills declare their own license via the SPDX \`license\` field in their
manifest.

## Status

Bootstrap in progress. The skill loader, marketplace and sideloading are being
implemented in the main application
(see [EuroNyxi/laravel-app](https://github.com/EuroNyxi/laravel-app), issues
#45, #46, #47, #48, #49).
