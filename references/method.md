# Method

## Decision Levels

- public-safe: structure complete and no unresolved risk hits.
- needs-review: benign hits or unclear boundary.
- do-not-publish: secrets, private data, copyrighted full text, database, or raw media found.

## Required Checks

1. Required files.
2. Frontmatter includes `name` and `description`.
3. README covers install, usage, exclusions, local private data.
4. No obvious secrets.
5. No raw private or copyrighted files.
6. No unresolved local absolute paths.
