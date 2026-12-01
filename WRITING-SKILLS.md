# Writing Skills for EuroNyxi

A practical guide for skill authors. The normative specification is
[FORMAT.md](./FORMAT.md); this guide explains how to use it and why it looks the way
it does.

## What a skill is

A skill teaches an EuroNyxi agent a new capability. Its core is one or more
**instruction files** in Markdown: these are injected into the agent's context when
the skill is enabled. Everything else (the manifest, permissions, secrets) is
metadata that makes the skill installable, safe, and discoverable.

## Anatomy of a skill

```
web-search/
├── skill.yml            # manifest: identity, permissions, secrets, requirements
├── README.md            # human documentation
└── instructions/
    ├── main.md           # default instructions
    └── mistral.md       # instructions tuned for one model family
```

## The manifest in practice

### Instruction files

Write instructions like you would write a system prompt for a capable colleague:

- lead with the goal ("Answer the user's question using web search results"),
- describe the workflow step by step,
- state limitations and failure behavior explicitly,
- keep it as short as possible while staying unambiguous.

The file is Markdown; headings and lists render fine for the model.

### Model variants

Models have different strengths. If a model needs a different workflow (not just
different wording), give it a variant:

```yaml
instructions:
  default: instructions/main.md
  variants:
    - models: ["zai-org/*"]        # all GLM models served by Hetzner Inference
      file: instructions/glm.md
    - models: ["mistral-large-latest"]
      file: instructions/mistral.md
```

The first matching variant wins; if none matches, `default` is used. Wildcards
(`*`) match within one segment or across segments. Do not duplicate whole files for
tiny wording changes; use variants only for genuinely different behavior.

### Permissions: least privilege

The EuroNyxi runtime enforces what a skill declared:

- `shell: none` for skills that are pure prompt instructions (the common case today),
- `network` patterns limit which URLs the skill's tools may call,
- `mcp` lists the MCP tools the skill depends on.

Do not request permissions "just in case". Reviewers check this in pull requests, and
users see the requested permissions before installing.

### Secrets

If your skill needs its own API key, declare it:

```yaml
secrets:
  - name: mojeek-api-key
    label: "Mojeek Search API key"
    description: "API key from https://www.mojeek.com/services/api/web-search/ — required for search queries."
    required: true
```

What happens with it:

1. During installation, EuroNyxi prompts the user for every required secret.
2. The values are stored **encrypted** on the user's installation only.
3. The skill never sees other skills' secrets, and secrets are never baked into
   instruction files.
4. Your `README.md` must explain each secret: what it is, where to get it, and what
   happens when it is not provided (for optional secrets).

Optional secrets (`required: false`) make sense when a skill degrades gracefully,
e.g. a search skill that also works without a key at reduced quality.

### Requirements

`requirements.euronyxi` is a Composer-style constraint checked before
installation. Use `services` for runtime dependencies (e.g. `docker` for skills
that execute code in the sandbox once #47 lands).

## README.md

Write for two audiences: the marketplace user (what does this do, should I install
it?) and the curious repo visitor. A good README has:

1. one-paragraph summary,
2. list of what the skill can and cannot do,
3. secrets and requirements with links,
4. example conversation or usage,
5. license note if not in the manifest.

## Checklist before you open a PR

- [ ] Directory name equals `id` in `skill.yml`
- [ ] `schema: 1` set
- [ ] All instruction files referenced in the manifest exist
- [ ] Permissions match what the instructions actually need
- [ ] Secrets declared, documented in README
- [ ] `README.md` covers requirements and secrets
- [ ] Valid SemVer `version`, sensible `requirements.euronyxi`

See [example-web-search/](./example-web-search/) for a complete, commented reference
skill.
