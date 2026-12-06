---
tier: prompts
type: prompt
status: active
date: 2026-12-06
---

# Scientific Article Review (Translation + Neoversity Review)

Standard workflow when the user sends a scientific paper (text, PDF, link, or excerpt) and asks `"розбери наукову статтю"` / `"зроби рецензію на статтю"`. Do not ask about format unless told otherwise.

## Step 1: Complete Russian Translation (Chunked)

1. Output a short plan first: how many parts and which sections each part covers.
2. Translate in logical chunks (1-2 pages or 1 section/subsection per turn), never summarizing or skipping content. Translate tables, figures/captions, formulas, and footnotes with source labels (e.g., `Табл. 2`).
3. Keep untranslatable ML/AI jargon in original English with Russian gloss on first mention (`retrieval-augmented generation (генерация с опорой на поиск)`). Mark ambiguous fragments explicitly instead of smoothing them over.
4. End each chunk with a parity check (`paragraphs/items in source vs translated`). Do not start the review before translation completes unless told otherwise.

## Step 2: Ukrainian Review (`300-500` words)

Wait for the user's draft insights after translation, then produce the review strictly in **Ukrainian** (`300-500` words) with these 5 sections:
1. **Вступ:** title, authors, research question, study goal.
2. **Методологія:** methods, data collection, statistical analysis.
3. **Результати:** key findings and significant trends.
4. **Ключові інсайти:** `2-3` user-selected takeaways grounded in concrete personal tasks (refine user's wording rather than inventing from scratch).
5. **Висновок:** main contribution and future research directions.

## Hard Constraints

- Concise summary + reflection, **no deep critical tear-down**.
- **ERC confidentiality (`DECISIONS_LOG.md`):** never name internal ERC systems; the only allowed product example in deliverable text is `StudyMate` (use generic terms like `"розмовний асистент"` for work insights).
- **Language purity:** zero English terms in parentheses or Latin script where established Ukrainian equivalents exist (e.g., use `втілений`, not `втілений (embodied)`).
- **No em-dashes or en-dashes (`U+2014`, `U+2013`):** use `-`, `,`, or `:`.
