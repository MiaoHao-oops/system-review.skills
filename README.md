# System Review Skills

This repository collects Codex skills for reviewing and classifying systems research papers.

## Skills

| Skill | Purpose |
| --- | --- |
| `classify-system-paper-novelty` | Analyze a systems paper PDF or text and classify its primary contribution into a four-level novelty hierarchy. |
| `extract-system-paper-challenges-insights` | Extract paired field challenges and key insights/designs from a systems paper PDF or text. |

## Repository Layout

```text
skills/
  classify-system-paper-novelty/
    SKILL.md
    agents/openai.yaml
    references/
    scripts/
  extract-system-paper-challenges-insights/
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
cp -R skills/extract-system-paper-challenges-insights "${CODEX_HOME:-$HOME/.codex}/skills/"
```

After installation, invoke it with:

```text
Use $classify-system-paper-novelty to analyze this systems PDF and assign a novelty level with evidence.
Use $extract-system-paper-challenges-insights to extract challenge-insight pairs from this systems paper PDF.
```

## Development

Validate a skill before publishing:

```bash
python3 /Users/haomiao/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/classify-system-paper-novelty
python3 /Users/haomiao/.codex/skills/.system/skill-creator/scripts/quick_validate.py skills/extract-system-paper-challenges-insights
```

Avoid committing generated paper text, PDF files, caches, or local editor settings.
