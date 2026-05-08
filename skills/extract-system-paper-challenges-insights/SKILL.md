---
name: extract-system-paper-challenges-insights
description: Extract challenge-insight pairs from systems research papers provided as PDFs, paper text, abstracts, or section excerpts. Use when asked to identify field challenges, motivation pain points, key observations, design insights, or how a systems paper's insights or mechanisms solve specific challenges, including common phrasing such as challenge/insight extraction or challange-insight pairs.
---

# Extract System Paper Challenges Insights

## Overview

Extract paired `Challenge -> Insight/Design` claims from a systems paper. Treat challenges as field pain points caused by hardware limits, workload properties, or architectural contradictions, and treat insights as the author's non-obvious observations or design intuitions that make progress possible.

Read `references/extraction-guide.md` before producing the final extraction unless the user already supplied a complete extraction rubric.

## Workflow

1. Ingest the PDF.
   - If a local PDF path is available, run `scripts/extract_pdf_text.py <paper.pdf> -o <paper>.txt`.
   - Prioritize title, abstract, introduction, motivation/background, design overview, evaluation, ablation studies, and conclusion.
   - If extraction quality is poor or only partial text is available, mark the result as provisional.

2. Locate challenges.
   - Search Introduction and Motivation/Background for `however`, `unfortunately`, `challenge`, `difficult`, `cannot`, `bottleneck`, `tradeoff`, `overhead`, `tail latency`, `scalability`, `contention`, and `limitation`.
   - Inspect motivation figures and microbenchmarks. A sharp performance cliff, saturation point, tail-latency spike, or utilization collapse often reveals the real challenge.
   - Identify hard constraints: finite registers/cache/memory, bandwidth ceilings, I/O path length, kernel/user transitions, synchronization cost, consistency limits, failure domains, and accelerator constraints.
   - Write each challenge as: `<goal> is hard because <obstacle/root cause>, under <workload/system condition>`.

3. Locate insights.
   - Search for `key observation`, `we observe`, `we find`, `insight`, `intuition`, `based on`, `instead of`, `exploit`, and `leverage`.
   - Read the beginning of the design section before the component details; authors usually state the design philosophy there.
   - Use ablation studies to reverse-engineer insights: if disabling a component collapses performance or correctness, infer the observation that justifies that component and mark it as inferred.
   - Distinguish insight from mechanism: "we implemented a lock-free queue" is a mechanism; "cache-line invalidation dominates lock overhead under high contention" is an insight.
   - Write each insight as: `Because <system/workload/hardware observation>, the design can <action that changes the tradeoff>`.

4. Pair challenges to insights.
   - Produce pairs, not separate lists. Each pair must explain how the insight or design attacks the challenge.
   - Allow one challenge to map to multiple insights, or one insight to address multiple challenges, but split them when the reasoning differs.
   - Include the concrete mechanism only after the insight, as the implementation of that insight.
   - Do not invent broad field claims unsupported by the paper. Label externally inferred claims as `Inferred`.

5. Quality-check the extraction.
   - A challenge should not be a generic goal such as "improve performance"; it needs a cause or conflict.
   - An insight should not be a feature list; it needs a non-obvious observation or design intuition.
   - Each pair should be testable against paper evidence from motivation, design, or evaluation.
   - If the user asks in Chinese, answer in Chinese.

## Output Format

Use this structure by default:

```markdown
**论文核心问题**
<one-sentence problem summary>

**Challenge-Insight 对**

| ID | Challenge | Key Insight | Design/Mechanism | 解决关系 | 证据 | 置信度 |
| --- | --- | --- | --- | --- | --- | --- |
| C1-I1 | <目标-障碍-原因> | <观察-利用方式> | <具体机制/系统设计> | <why it addresses the challenge> | <section/figure/experiment signal> | High/Medium/Low |

**未完全覆盖的挑战**
- <challenge that the paper identifies but only partially solves, if any>

**边界与不确定性**
- <PDF extraction limits, inferred insights, mixed evidence, or missing sections>
```

For deep reviews, add a short `Problem -> Challenges -> Insights -> Mechanisms -> Evidence` chain after the table.

## Resources

- `references/extraction-guide.md`: detailed challenge and insight signals, templates, and anti-patterns.
- `scripts/extract_pdf_text.py`: local helper for extracting text from PDFs before analysis.
