---
name: github-skill-release-check-skill
description: "Use this skill before publishing or updating a Codex Skill on GitHub. It checks required files, SKILL.md frontmatter, README completeness, secret patterns, local paths, private data, copyrighted files, OCR dumps, PDFs, databases, media, and release readiness. Use for public, semi-public, and private-release decisions."
---

# GitHub Skill Release Check Skill

Use this skill before GitHub upload, push, or release of any Codex Skill.

## Workflow

1. List files.
2. Check required structure.
3. Validate `SKILL.md` frontmatter.
4. Scan for secrets, local paths, private data, and disallowed file types.
5. Classify release level: public-safe, needs review, or do not publish.
6. Produce an upload decision report.

## Required Files

- `SKILL.md`
- `README.md`
- `references/`
- `examples/`
- `.gitignore`

## Do Not

- Do not push first-time public repositories without user confirmation.
- Do not ignore uncertain copyright, privacy, or credential hits.
