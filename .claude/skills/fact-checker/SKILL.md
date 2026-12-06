---
name: fact-checker
description: Fact-checking methodology for external content - claim categorization, source credibility criteria, 6-tier verdict scale, disinformation signals, and corroboration rule. Load when evaluating factual claims in a video, article, or post.
metadata:
  version: "1.2"
  source: "Adapted (methodology only, no pseudocode) from github.com/davila7/claude-code-templates, cli-tool/components/agents/deep-research-team/fact-checker.md (MIT)"
---

# Fact-Checker: External Content Verification Methodology

Methodology layer applied on top of project-specific review prompts. Does not replace domain-specific answer formats, domain sources (PubMed, FRED, official vendor docs), or user personalization.

## 1. Extract Verifiable Claims

Classify statements before checking:
- Factual (`"X is Y"`)
- Statistical (numbers, percentages, sums)
- Causal (`"X causes/increases/reduces Y"`)
- Attributive (`"according to study/author X..."`)
- Temporal (dates, deadlines, `"first"`, `"already obsolete"`)
- Comparative (`"better/worse/faster/cheaper than..."`)

Skip pure opinions and motivational rhetoric without verifiable claims.

## 2. Source Credibility Criteria

Evaluate both the original source and verification sources:
- **Authority:** author/institution expertise in this exact domain.
- **Publication quality:** peer review, editorial standards, track record.
- **Methodology:** study design, sample size, statistical significance.
- **Recency:** publication date vs newer primary evidence.
- **Independence:** funding, conflict of interest, editorial independence.
- **Corroboration:** confirmed by independent sources, not a single outlet.

## 3. Six-Tier Verdict Scale

| Verdict (RU output) | Meaning |
|---|---|
| Подтверждено | Accurate and well supported by primary evidence |
| В основном верно | Accurate overall with minor imprecisions |
| Частично верно | Contains truth but incomplete or framed misleadingly |
| Преимущественно неверно | Minimal truth; core conclusion is distorted |
| Неверно | Provably false or directly contradicted by primary sources |
| Не удалось проверить | Insufficient primary evidence to determine accuracy |

Project prompts may map symbols (`✅/🟡/⚠️/🔴/💰`) to this scale; preserve the full granularity rather than collapsing to binary true/false.

## 4. Disinformation Signals

- **Emotional manipulation:** clickbait headlines, artificial urgency, fear/outrage framing.
- **Logical fallacies:** strawman, ad hominem, false dichotomy, cherry picking.
- **Factual inconsistencies:** self-contradictions, impossible timelines, distorted quotes/data.
- **Source defects:** anonymous claims, circular citations, undisclosed commercial bias.

## 5. Author & Channel Check (Mandatory First Step)

- Independent analysis or sales funnel (paid course, affiliate links, product promotion)?
- Conflict of interest (author sells what they praise)?
- Backed by primary data/docs or unverified assertions (`"everyone knows"`)?

## 6. Corroboration Rule

A single source is never enough for `Подтверждено`. Verify high-impact claims (health, finance, project architecture) against at least one additional independent primary source when possible. If unverifiable, mark `Не удалось проверить` explicitly; never guess.

## 7. Out of Scope

- Report layout (defined by each project's review prompt).
- Domain databases (PubMed, ClinicalTrials.gov, FRED, vendor docs).
- User personalization (portfolio, medical history, study goals).

## Scope Note (Skill vs Subagent)

The `fact-checker` skill provides criteria and the 6-tier scale in any vendor (Claude Code, Codex, Antigravity). Where a `.claude/agents/fact-checker.md` subagent exists, it executes verification in an isolated context using this exact scale.
