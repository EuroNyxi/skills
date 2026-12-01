# EuroNyxi Skill Format

This document specifies the skill format for EuroNyxi. The current format version is
**schema 1**. Every skill published in this repository must follow it. The EuroNyxi
application validates each manifest at load time; skills that fail validation are
rejected and reported to the user.

## Layout

A skill is a directory at the repository root:

```
<skill-id>/
├── skill.yml          # required — the manifest
├── README.md          # required — human-facing documentation
├── instructions/      # required — at least one instruction file
│   ├── main.md        # default instructions
│   └── mistral.md     # optional model-specific variants
└── assets/            # optional — scripts, templates, ...
```

The directory name must equal the `id` field in `skill.yml`.

## Manifest (`skill.yml`)

### Identity

| Field         | Type     | Required | Description |
|---------------|----------|----------|-------------|
| `schema`      | integer  | yes      | Manifest format version. Currently `1`. |
| `id`          | string   | yes      | Unique slug (lowercase, `a-z0-9-`), must match the directory name. |
| `name`        | string   | yes      | Display name. |
| `version`     | string   | yes      | Skill version, [SemVer](https://semver.org/). |
| `description` | string   | yes      | One to two sentences, shown in the marketplace listing. |
| `author`      | string   | yes      | Author name or handle. |
| `license`     | string   | yes      | SPDX identifier (e.g. `MIT`). |
| `tags`        | string[] | no       | Discovery tags. |
| `homepage`    | string   | no       | URL for issues and discussion. |

### Entry points

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `instructions.default`  | string | yes | Path to the default instruction file, relative to the skill directory. |
| `instructions.variants` | list  | no  | Model-specific instruction overrides. |

Each variant has:

| Field     | Type     | Required | Description |
|-----------|----------|----------|-------------|
| `models`  | string[] | yes      | Model filter: exact model names (e.g. `mistral-large-latest`) or wildcard patterns (e.g. `zai-org/*`). |
| `file`    | string   | yes      | Path to the instruction file for this variant. |

**Matching:** the first variant whose `models` filter matches the agent's active model
wins. If no variant matches, `default` is used. `default` is therefore always required.

### Permissions

Skills declare what they are allowed to do. Permissions are enforced by the EuroNyxi
runtime, not by the skill itself.

| Field      | Type     | Required | Description |
|------------|----------|----------|-------------|
| `shell`    | enum     | yes      | `none`, `restricted`, or `full`. `restricted` and `full` require the sandboxed shell (EuroNyxi issue #47). |
| `network`  | string[] | yes (may be empty) | URL patterns the skill may access, e.g. `https://api.qwant.com/*`. |
| `mcp`      | string[] | yes (may be empty) | MCP tools the skill requires (see EuroNyxi issue #46). |

### Requirements

Machine-readable requirements let the application check compatibility before
installing. Human-facing explanations belong in the skill's `README.md`.

| Field        | Type     | Required | Description |
|--------------|----------|----------|-------------|
| `euronyxi`   | string   | yes      | Version constraint of the EuroNyxi application (Composer-style, e.g. `>=0.1`). |
| `services`   | string[] | no       | Runtime services that must be present (e.g. `docker`). |
| `notes`      | string   | no       | Short machine-readable hint shown as a warning (e.g. required API keys). |

## Format versioning

`schema` versions the manifest format itself, independently of a skill's own
`version`. Whenever this format changes incompatibly (fields renamed, semantics
changed), `schema` is incremented and this document gets a migration note. The
skill loader in EuroNyxi supports every released schema version, so existing skills
keep working across format changes.

## README.md

Each skill's `README.md` explains for humans:

- what the skill does and when to use it,
- requirements and setup steps (API keys, services),
- usage examples,
- (optional) screenshots.

## Validation rules

The skill loader rejects a skill when any of the following is true:

1. `schema` is unknown or unsupported.
2. Required fields are missing or have the wrong type.
3. `id` does not match the directory name, or contains invalid characters.
4. `version` or the `euronyxi` constraint is not a valid SemVer expression.
5. A referenced instruction file does not exist inside the skill directory.
6. A file path escapes the skill directory (`..`, absolute paths).
7. A `network` entry is not a valid URL pattern.

## Complete example

```yaml
schema: 1

id: web-search
name: "Web Search"
version: 0.1.0
description: "Searches the web with Qwant and summarizes the results."
author: "André Scholz"
license: MIT
tags: [search, web]

instructions:
  default: instructions/main.md
  variants:
    - models: ["mistral-large-latest"]
      file: instructions/mistral.md
    - models: ["zai-org/*"]
      file: instructions/glm.md

permissions:
  shell: none
  network:
    - "https://api.qwant.com/*"
  mcp: []

requirements:
  euronyxi: ">=0.1"
  services: []
  notes: "Requires a Qwant API key in the agent settings."
```
