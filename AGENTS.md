# AGENTS.md

Guidance for AI coding agents working in this repository.

## Project

This is the community skill repository for EuroNyxi. Each top-level directory is a
skill: a \`skill.yml\` manifest, a \`README.md\`, and Markdown instruction files
under \`instructions/\`. The normative specification is FORMAT.md (schema 1);
WRITING-SKILLS.md is the author guide.

## Commands

- Validate all manifests: \`pip install pyyaml && python3 scripts/validate_skills.py\`
  (CI runs this on every PR and push to main; keep it green)
- Reference skills: \`example-web-search\` (network + secrets), \`example-datetime\`
  (sandboxed shell)

## Conventions

- Everything in English: issues, PRs, docs, manifests.
- Branches: \`<issue-number>-<slug>\`. PRs are squash-merged; use \`Closes #N\`.
- Manifest changes that break compatibility require a new \`schema\` version plus a
  migration note in FORMAT.md; the loader in EuroNyxi/laravel-app must keep
  supporting released schemas.
- Skills grant least-privilege permissions; secrets are never written into
  instruction files; every secret must be explained in the skill's README.md.
- Repository docs and scripts are AGPL-3.0; each skill declares its own license in
  its manifest.
