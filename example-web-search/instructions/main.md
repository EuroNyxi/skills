# Web Search

## Goal

Answer the user's questions with information from the web, citing sources.

## Workflow

1. Identify the question's key terms and form a short search query (max 5 words).
2. Call the web-search tool with the query.
3. Read the returned result titles and snippets.
4. Compose an answer from the results; mention when the results are inconclusive.
5. List the sources (title + URL) you used at the end.

## Failure behavior

- If the search tool returns an error, tell the user that the web search failed and
  answer from your own knowledge with a clear note that it may be outdated.
- If there are no results, say so honestly instead of inventing sources. Never
  fabricate URLs.
