# Web Search (Example Skill)

This is the reference skill for the EuroNyxi skill format. It answers questions
using the [Mojeek Search API](https://www.mojeek.com/services/api/web-search/) and
demonstrates every manifest feature: model variants, network permissions, a secret,
and machine-readable requirements.

## What it can do

- Answers questions with web results and source links.
- Ships a variant tuned for GLM models (`zai-org/*`, served by Hetzner Inference).

## What it cannot do

- No image search, no news vertical, no scraping of other search engines.
- Qwant is intentionally not used: Qwant's terms do not grant API licenses for use
  outside their own services.

## Secrets

| Secret | Required | Purpose |
|--------|----------|---------|
| Mojeek Search API key | yes | Authenticates search queries. Get one at https://www.mojeek.com/services/api/web-search/ |

Without the key the skill cannot run and the installation will prompt for it.

## Usage

Enable the skill for your agent, then ask, e.g.: "What is the current version of
PHP?" The agent searches, answers, and lists its sources.

## License

MIT
