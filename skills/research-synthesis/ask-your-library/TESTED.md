# Evidence — Ask your library

**Status:** draft / HOLD. The search and page reading have been run by an agent; no person has tried the card without help.

## What was run
- **When and where:** 2026-12-26, Glassy 2.87.0, two test instances built from source with made-up people and made-up files. Not on Glassy's cloud, not in Glassy Desktop.
- **Files:** a 13-page heat pump manual, an insurance policy, building rules and a Word file of recipes, all invented.

| Case | Result |
|---|---|
| A question in other words than the manual uses | The manual's page 10 came back with its sentence and a link to that page |
| `glassy_read_document` with `pages` | Returned the text of the named pages only |
| A note that names the file, the page and the link | Created; the link opened the PDF at that page |
| A folder shared with one group | A member and that member's agent found and read the file |
| Someone outside the group | Did not find it; opening it by id answered 404 |

## Not run
- The prompt from start to finish in Claude, ChatGPT, Hermes or another agent app. The calls above were made one by one by an agent.
- A comparison with and without this card.
- A scan with no text, two files that disagree, and search in words-only mode.
- A person using the card without help, and any accessibility check.

## Claims and where they come from
- Tools and parameters: `capabilities.json` in this repository.
- Page links, shared folders and who can find what: the runs above.
- "A scan can't be searched" and "still being read": the app's own Help and docs, not run here.

## Clean-up
Both test instances are temporary and hold no real data.

## Next
One person asks one real question of their own files and opens the page.
