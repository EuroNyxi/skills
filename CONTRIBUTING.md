# Contributing to EuroNyxi Skills

Thanks for contributing a skill! Skills are the main way EuroNyxi grows.

## Ground rules

- Everything in this repository is **English**: issues, PRs, docs, manifests.
- Repository documentation and scripts are AGPL-3.0. Your skill keeps its own
  license via the SPDX \`license\` field of its manifest.
- Never put secrets, credentials or personal data in instruction files or examples.

## Writing a skill

1. Read [FORMAT.md](./FORMAT.md) (the normative specification) and
   [WRITING-SKILLS.md](./WRITING-SKILLS.md) (the practical guide).
2. Start from [example-web-search](./example-web-search/) and adapt it.
3. Use least-privilege permissions: only the network patterns, shell level and
   MCP tools the skill really needs.
4. Declare every credential as a secret in the manifest and explain each secret in
   your \`README.md\`: what it is, where to get it, what happens without it.

## Validating

Validate all manifests locally before opening a PR:

\`\`\`bash
pip install pyyaml
python3 scripts/validate_skills.py
\`\`\`

CI runs the same validator on every pull request and push to main. A red validator
means the manifest does not comply with FORMAT.md.

## Workflow

1. Fork, then create a branch named \`<issue-number>-<slug>\` (descriptive name if
   no issue exists).
2. One skill or one fix per pull request.
3. Reference the issue with \`Closes #N\` in the PR description. PRs are
   squash-merged.
4. Use the issue forms (skill bug report / new skill request) for issues.
