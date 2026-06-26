# github-skill-release-check-skill

`github-skill-release-check-skill` checks whether a Codex Skill is ready to upload or update on GitHub.

## What It Is

It is a release gate for structure, secrets, privacy, copyright, local paths, and public-boundary readiness.

## Use Cases

- Check a new Skill before first upload.
- Review an existing Skill before push.
- Decide public, semi-public, or private.
- Generate a release risk report.

## Install

```bash
mkdir -p ~/.codex/skills
cp -R github-skill-release-check-skill ~/.codex/skills/github-skill-release-check-skill
```

## Usage

```text
Use github-skill-release-check-skill to check ./my-skill before GitHub upload.
```

## Not Public

No private project data, tokens, PDFs, OCR text, databases, customer files, or account exports are included.

## Local Private Data

Run checks locally against the target folder:

```bash
python3 scripts/check_skill_release.py /path/to/skill
```
