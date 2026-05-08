# System Review Skills

This repository collects Codex skills for reviewing and classifying systems research papers.

## Skills

| Skill | Purpose |
| --- | --- |
| `classify-system-paper-novelty` | Analyze a systems paper PDF or text and classify its primary contribution into a four-level novelty hierarchy. |

## Repository Layout

```text
skills/
  classify-system-paper-novelty/
    SKILL.md
    agents/openai.yaml
    references/
    scripts/
```

Each skill is self-contained. Keep user-facing repository documentation at the repository root, and keep each skill folder limited to files that directly support that skill.

## Install Locally

Copy a skill folder into Codex's local skills directory:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/classify-system-paper-novelty "${CODEX_HOME:-$HOME/.codex}/skills/"
```

After installation, invoke it with:

```text
Use $classify-system-paper-novelty to analyze this systems PDF and assign a novelty level with evidence.
```

## Development

Validate a skill before publishing:

```bash
python3 /Users/haomiao/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/classify-system-paper-novelty
```

Avoid committing generated paper text, PDF files, caches, or local editor settings.
