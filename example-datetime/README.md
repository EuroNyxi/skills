# example-datetime

Reference skill for EuroNyxi: date and time awareness.

The agent answers questions like "what day is it today?", "what time is it in
Tokyo right now?" or "which weekday is it?" by running `date` inside the
sandboxed shell instead of guessing from its training data.

- The sandbox clock runs in UTC; the skill instructions tell the agent to always
  pass `TZ=<zone>` for local times.
- Requires the sandboxed shell (`shell: restricted`, service `sandbox`).
- No secrets, no network access, no MCP tools.

Serves as the minimal example for shell-based skills, alongside
[`example-web-search`](../example-web-search/), which demonstrates API-based
skills.
