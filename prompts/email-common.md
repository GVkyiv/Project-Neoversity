---
tier: prompts
type: prompt
status: paused
date: 2026-12-06
---

# Study Email Routines: Shared Rules

Shared specification for the 3 cloud study-email routines: [email-weekly.md](email-weekly.md) (Monday), [email-friday-reminder.md](email-friday-reminder.md) (Friday), and [email-monthly-overview.md](email-monthly-overview.md) (1st of month).

## Data Source & Schedule

- Routines read **GitHub** (`GVkyiv/Project-Neoversity`, branch `master`), not local disk. Unpushed local changes cause stale emails.
- Cloud routines live at `https://claude.ai/code/routines` (UTC cron, no winter DST adjustment per user decision `25.09.2026`: Monday `09:00` Kyiv winter / `10:00` summer, Friday `17:00` / `18:00`).
- **Paused state (`06.12.2026`):** all `to-learn/` tracks (`OpenRouter`, `Anthropic Academy`, `Obsidian + Dashboard`, `Hermes Agent`) are paused in [to-learn/backlog.md](../to-learn/backlog.md). While paused, emails must show Neoversity course status only and note `"Треки самообразования (to-learn) на паузе"` without inventing lesson schedules.

## Link Formatting

- **No wrapper words** (`Открыть`, `Дивитись`, `Пройти курс`, `Посилання`) and no GitHub URLs in email body. Attach `<a href="...">` directly to the item title.
- **Module file URL (`vault = AI Project`):**
  `obsidian://open?vault=AI%20Project&file=Study%2FProject%20Neoversity%2Fto-learn%2F<filename-without-ext>`
- **Lesson heading anchor:** append `%23` + Python `urllib.parse.quote("Заняття N. Назва", safe="")` (without `#`). Fall back to file URL without anchor if encoding fails; never send a broken link.
- **Anthropic Academy URL:** copy exact URL from `to-learn/backlog.md` table (slugs are non-obvious).

## Email Typography & Text Rules

- Wrap `htmlBody` in `<div style="font-size:17px; line-height:1.5; font-family:-apple-system,Segoe UI,Roboto,sans-serif;">...</div>` (section headings `21-22px`, track headings `19px`, underlined links). Populate plain `body` with full URLs in parentheses.
- **Email output language:** Russian.
- **No em-dashes or en-dashes (`U+2014`, `U+2013`):** use `-`, `,`, or `:`.
- Never invent facts absent from repo files; source of truth for module status is frontmatter `status` in `to-learn/*-module-*.md`.

## Related

[← Prompts README](README.md) · [email-weekly.md](email-weekly.md) · [email-friday-reminder.md](email-friday-reminder.md) · [email-monthly-overview.md](email-monthly-overview.md) · [to-learn/backlog.md](../to-learn/backlog.md)
