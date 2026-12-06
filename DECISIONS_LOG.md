# DECISIONS LOG (Compact Index)

Fixed architectural principles (`#1..#16`) and confidentiality boundaries. Full case histories and justifications live in [archive/decisions-detail.md](archive/decisions-detail.md).

## Critical: ERC Confidentiality in Public Submissions

- **Never name internal ERC systems or work projects** in any homework, article review, or public file (`tier*/`, `capstone-studymate/`, root docs).
- **Only allowed cross-cutting product example in submissions:** `StudyMate`. Use generic phrasing (`"internal support assistant"`, `"internal document workflow"`) when transferring work insights into coursework; keep specifics strictly in gitignored `erc-work/`.

## Core Architectural Principles (`#1..#16`)

| # | Principle | Operational Rule |
|---|---|---|
| 1 | Prompt constraints != technical guarantee | Enforce hard exclusions via code, schema validation, thresholds, or tool gates rather than prompt text alone. |
| 2 | Temperature != factual accuracy | `temperature=0` only stabilizes closed-set outputs; design schema/task deterministically. |
| 3 | Streamlit/Gradio are prototypes only | Use for demos/HWs; real multi-user apps need separate API + frontend. |
| 4 | Separate retrieval from generation | Gate generation on explicit similarity/confidence thresholds (e.g. `0.75` in StudyMate). |
| 5 | Self-reported user level is unverified | Display explicit caveats (`st.warning`) and avoid blind trust in self-assessment. |
| 6 | LangChain vs LangGraph | Chains/tools (`LangChain`) vs stateful/cyclic orchestration (`LangGraph`). |
| 7 | Course copy-paste traps | Always verify imports, encodings, and API signatures from lecture code before reusing. |
| 8 | Frameworks & Pydantic | Use LangGraph/Pydantic when state, retries, or strict contracts matter; skip for simple single-call scripts. |
| 9 | Per-action autonomy | Enforce irreversible-action gates in the execution environment, not in prose. |
| 10 | Course agent examples | Borrow architectural patterns from lecture demos, rewrite production code cleanly. |
| 11 | Multi-agent ROI | Default to single agent; add multi-agent only when parallel/isolated roles pay off. |
| 12 | MCP vs A2A | MCP connects tools/data vertically; A2A coordinates peer agents horizontally. |
| 13 | Critic role | Independent verification pass catches arithmetic, logic, and schema drift before delivery. |
| 14 | `Prompt -> Workflow -> Agent` | Start with the simplest deterministic pattern; escalate complexity only when measured. |
| 15 | `DRY_RUN` (`Plan -> Execute`) | Require dry-run / simulation before destructive or external state-changing actions. |
| 16 | Pilot Card (`Work\`) | Track hours saved and `Scale / Pivot / Kill` for corporate automations (skipped for personal/study utilities). |

## Related

- [Full cases & rationale](archive/decisions-detail.md)
- [README.md](README.md) · [STATE.md](STATE.md) · [CAPSTONE_STUDYMATE.md](capstone-studymate/CAPSTONE_STUDYMATE.md)
