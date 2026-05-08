# Skills Index

## `classify-system-paper-novelty`

> inspired by [Prof. Peng's novelty classification methodology for CV papers](https://pengsida.notion.site/literature-tree-literature-review-novelty-tree-challenge-insight-tree-f8b36e484b344a2893a94e4608b72ec2).

Classifies systems research papers into four novelty levels:

1. Seminal Abstraction
2. Seminal Mechanism
3. Seminal Policy
4. Architecture and Optimization

Install by copying `skills/classify-system-paper-novelty/` into `${CODEX_HOME:-$HOME/.codex}/skills/`.

## `extract-system-paper-challenges-insights`

Extracts paired challenges and insights from systems research papers. The skill treats challenges as field pain points caused by hardware limits, workload properties, or architectural contradictions, and treats insights as non-obvious observations or design intuitions that explain why the solution works.

Default output is a `Challenge -> Key Insight -> Design/Mechanism -> Evidence` table.

Install by copying `skills/extract-system-paper-challenges-insights/` into `${CODEX_HOME:-$HOME/.codex}/skills/`.
