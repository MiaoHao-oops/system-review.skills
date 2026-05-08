---
name: classify-system-paper-novelty
description: Analyze systems research papers from PDFs, paper text, abstracts, or section excerpts and classify their primary contribution into a four-level novelty hierarchy for system work. Use when asked to evaluate, grade, review, summarize, or compare systems paper novelty, especially around seminal abstraction, seminal mechanism, seminal policy, architecture integration, or workload-specific optimization.
---

# Classify System Paper Novelty

## Overview

Classify a systems paper by the highest novelty level that its primary contribution can defend with textual evidence. Treat the classification as a claim about the paper's core research contribution, not its writing quality, evaluation strength, or publication venue.

Read `references/novelty-rubric.md` before producing a classification unless the user already supplied the rubric in the prompt.

## Workflow

1. Ingest the paper.
   - If a PDF path is available, extract text with `scripts/extract_pdf_text.py <paper.pdf> -o <paper>.txt`.
   - If extraction is poor, inspect the title, abstract, introduction, design, implementation, evaluation, and conclusion manually from the PDF.
   - If only partial text is available, state that the classification is provisional.

2. Identify the paper's primary claim.
   - Find the title, abstract, introduction contributions, problem statement, and design overview.
   - Extract the resource or system object being abstracted, the mechanism being introduced, the policy being optimized, and the workload or integration target.
   - Separate the authors' stated novelty from implementation details and evaluation claims.

3. Map evidence to levels.
   - Use Level 1 only when the paper defines a new way for an OS or system layer to represent, virtualize, or reason about hardware resources.
   - Use Level 2 when the main novelty is a foundational mechanism or primitive that enables a hardware or system operation that was previously unavailable or impractical.
   - Use Level 3 when the main novelty is an arbitration, scheduling, allocation, placement, replacement, or timing policy over existing abstractions and mechanisms.
   - Use Level 4 when the main novelty is integration of known ideas into a runnable architecture or targeted optimization for a specific workload, platform, or deployment.

4. Choose the classification.
   - Assign one primary level. Add secondary levels only as context.
   - Prefer the highest level only if the paper's own contribution, not just its background, satisfies that level.
   - Demote claims that reuse existing abstractions or mechanisms and mainly improve engineering, performance, or applicability for a specific target.
   - Do not promote a paper because it is influential, highly cited, broadly evaluated, or the first implementation in a product.

5. Report concise evidence.
   - Cite concrete paper signals: contribution bullets, named abstraction or mechanism, algorithm objective, system architecture, and evaluation target.
   - Include uncertainty when the text is missing, scanned, or ambiguous.
   - If the user asks in Chinese, answer in Chinese.

## Output Format

Use this structure by default:

```markdown
**Novelty 等级：Level X - <label>**

**判定理由**
- <reason tied to the paper's primary contribution>
- <reason tied to what it is not>
- <reason tied to evidence from abstract/introduction/design/evaluation>

**关键证据**
- `问题/目标`：...
- `核心贡献`：...
- `依赖的已有抽象/机制`：...
- `主要决策对象`：...

**边界与不确定性**
- <state any missing text, mixed contribution, or competing classification>
```

For comparison requests, produce a table with paper, primary contribution, level, and one-sentence justification, then add notes for borderline cases.

## Resources

- `references/novelty-rubric.md`: detailed level definitions, decision questions, evidence indicators, and borderline rules.
- `scripts/extract_pdf_text.py`: local helper for extracting text from PDFs before classification.
