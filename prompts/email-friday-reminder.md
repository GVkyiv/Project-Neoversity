---
tier: prompts
type: prompt
status: paused
date: 2026-12-06
---

# Email 2: Friday Status Reminder

Cloud routine sent Fridays (`18:00` Kyiv summer / `17:00` winter). Follow link, typography, and pause rules in [email-common.md](email-common.md).

## Content (Russian Output, No `U+2014`/`U+2013`)

- If `to-learn/backlog.md` tracks are `paused`, ask only for a quick status check on the active Neoversity course (`STATE.md` / `NOW.md`) and remind to run `git push` after local updates.
- When `to-learn/` tracks are active, list the same active items from Monday's [email-weekly.md](email-weekly.md) and remind of the two update paths:
  1. Tell Claude Code in `Project Neoversity` which lessons finished (`git commit` + `git push`).
  2. Tick checkboxes manually in Obsidian, then run `git push` (routines read GitHub `master`, not local disk).

## Related

[← Prompts README](README.md) · [email-common.md](email-common.md) · [email-weekly.md](email-weekly.md) · [email-monthly-overview.md](email-monthly-overview.md)
