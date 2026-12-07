---
tier: prompts
type: prompt
status: active
date: 2026-12-06
---

# Forensic Math & Calculator Verification (Mode B Annex)

Extension to [homework-reviewer.md](homework-reviewer.md). Auto-triggered whenever a homework contains **any** numbers, calculations, tables with metrics/money/percentages, budgets, TCO/ROI models, or slides with quantitative claims.

## Hard Execution Rule: Shared Calculator Only (No Mental Math)

- **Mandatory tool use:** run the shared exact-`Decimal` calculator (`py -3 "C:\Users\genad\.gemini\config\skills\calc\scripts\calc.py"` or `D:\Documents\Google Drive\AI Project\AI Auditor\skills\calc\scripts\calc.py`: `sum`, `eval`, `split`, `reconcile`, `batch`) for **every** sum, product, percentage split, ROI/TCO, payback calculation, and cross-document delta. Never rely on mental arithmetic.
- **Anti-Sycophancy rule:** claiming `"numbers match / no discrepancies"` without a Reconciliation Matrix and printed calculator equations invalidates the review.
- **Strict delta rule:** any `Delta != 0` between detailed tables, prose/executive summary, and slides is automatically logged as a `P0` Data Desynchronization blocker (`score <= 60`).

## Phase A: Extract-Then-Reconcile Matrix

Extract every numeric metric from all homework files before evaluating prose. Build the reconciliation table:

`| Показник | Таблиця (розрахунок) | Текст / Summary | Слайди | Дельта | Статус |`

## Phase B: 7 Deterministic Forensic Checks (via Python Calculator)

1. **Table Sums & Products:** independently sum every table column/row and recompute every `qty * rate = total` via Python. Print the full equation (`Table [Name], Col [Name]: a + b + ... = actual`). Difference `>= 1` unit = arithmetic defect.
2. **Components Reconciliation:** verify `Part 1 + Part 2 + ... = Declared Total` (savings, TCO, annual benefits) across summary and slides; list any added/dropped line items when `Delta != 0`.
3. **CFO Sanity Check:** compare `Annual Opex` vs `Annual Benefits` (`Opex > Benefits` = negative cash flow), verify `3-year cumulative benefit > 3-year TCO`, and reject payback calculations that omit recurring monthly Opex.
4. **Matrix Join Verification:** recompute every `Impact x Likelihood` risk/threat cell against its rubric matrix; flag priority mismatches (`P1` vs `P2`).
5. **Entity & Role Roster Reconciliation:** list allowed team roles from the brief (e.g. `5 ML, 2 MLOps, 3 Backend, 1 AI PM`); flag any unassigned or `"phantom"` owner in RACI/checklists unless external outsource is stated.
6. **Ratios, Splits & Brief Quotas:** verify percentage splits sum to `100%` and match across docs/slides; verify hard brief counts (minimum ADR alternatives, slide limits, checklist item ranges, threat counts by severity/LLM category).
7. **Claims vs Data Logic & Constants:** verify comparative claims (`"X is cheaper than Y"`) against calculated totals, and verify constant technical parameters (dataset size, per-request cost, GPU/server specs, release dates) across all files.

## Report Integration (Ukrainian)

Insert into the [homework-reviewer.md](homework-reviewer.md) report:
- **Матриця звірки чисел та дельт:** Phase A table.
- **Таблиця ревізійних перевірок (1-7):** check name, expected formula, actual Python-verified equation, delta, pass/fail status, exact file/section location.
