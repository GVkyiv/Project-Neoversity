---
tier: prompts
type: prompt
status: paused
date: 2026-12-06
---

# Email 1: Monday Weekly Study Plan

Cloud routine sent Mondays (`10:00` Kyiv summer / `09:00` winter). Follow shared rules in [email-common.md](email-common.md).

## Data Sources

1. **Neoversity block (mandatory, always first):**
   - `CALENDAR.md`: active discipline, start/end dates, status.
   - `STATE.md`: current topic, submitted homework.
   - `PROGRAM.md`: discipline topics, graded assignment weights.
2. **`to-learn/` tracks (`to-learn/backlog.md`, section `## Активно сейчас`):**
   - **Check pause status first:** if `to-learn/backlog.md` marks tracks as `paused`, skip track lesson blocks and include one short line `"Треки to-learn на паузе (фокус на Neoversity)."`
   - When active, for module-file tracks (`to-learn/<track>-module-*.md`): select first file with frontmatter `status != done` (tie-break: lowest `queue`); read `week` from frontmatter and lesson checkboxes from body.
   - When active, for Anthropic Academy (`to-learn/backlog.md`, **Track 2**): select first row not marked `освоено` using the exact table URL.

## Tails Rule (`ХВОСТИ`)

When tracks are active, if the selected current module's `week` end date is earlier than today and unchecked lessons remain, list them under `ХВОСТИ` before the current week block. Never modify `week`, `queue`, or `status` automatically.

## Email Structure (Russian Output, No `U+2014`/`U+2013`)

- `Неделя: <dates>`
- `[If active tails exist] ХВОСТИ: осталось с прошлых недель`
- `NEOVERSITY (обязательно, первым)`: discipline, dates, week `N` of `M`, days left, current topic (`STATE.md`), nearest graded works & weights.
- `ЧТО УЧИМ НА ЭТОЙ НЕДЕЛЕ`: either `"Все треки to-learn на паузе."` or active track blocks (`1. OBSIDIAN`, `2. OPENROUTER`, `3. ANTHROPIC ACADEMY`) with 2-3 summary bullets and linked lessons.
- Footer: `"В пятницу придёт письмо с просьбой обновить статусы."`

## Related

[← Prompts README](README.md) · [email-common.md](email-common.md) · [email-friday-reminder.md](email-friday-reminder.md) · [email-monthly-overview.md](email-monthly-overview.md) · [to-learn/backlog.md](../to-learn/backlog.md)
