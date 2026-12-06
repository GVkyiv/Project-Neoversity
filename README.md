---
title: "Neoversity MSc: обучение + мост к работе"
---

# Project Neoversity

Главный учебный репозиторий двухлетней магистратуры **MSc in Computer Science (Artificial Intelligence Product Management)** в Neoversity (GoIT / Woolf University). Собирает лекции, домашние задания, архитектурные выводы и практические разборы в одном месте так, чтобы с ними одинаково работали Claude Code, Codex и Antigravity.

## Зачем создавался и статус

Проект решает четыре задачи:
1. **Структурированная память курса:** все материалы разложены по `tier1/`, `tier2/`, `tier3/`, а не теряются в разрозненных чатах.
2. **Портативность:** простые markdown и `.ipynb` файлы без привязки к одному ИИ-провайдеру.
3. **Мост к реальной работе (ERC):** отдельная локальная ветка `erc-work/` (в `.gitignore`) переносит изученные подходы на внутренние рабочие задачи.
4. **Критический фильтр контента:** в [ai-trends/](ai-trends/README.md) внешние видео и статьи об ИИ проходят факт-чек и оценку применимости.

**Статус:** активный учебный проект (#1 в реестре `AI Auditor`, сейчас курс `Interaction Design and Design Thinking for UX/UI`, актуальный срез в [STATE.md](STATE.md)). Треки самообразования в `to-learn/` и облачные рассылки поставлены на паузу `06.12.2026`.

## Как устроен и как пользоваться

- **Учебные уровни:** `tier1/`, `tier2/`, `tier3/` (внутри каждой дисциплины: описание курса и папка `homework/`).
- **Быстрый старт контекста:** [STATE.md](STATE.md) (актуальное состояние), [CALENDAR.md](CALENDAR.md) (график дисциплин), [PROGRAM.md](PROGRAM.md) (программа), [DECISIONS_LOG.md](DECISIONS_LOG.md) (короткий индекс принципов `#1..#16` и правила конфиденциальности).
- **Практические ветки:** `erc-work/context.md` (локально, не попадает в GitHub), [ai-trends/](ai-trends/README.md) (разбор видео), [to-learn/backlog.md](to-learn/backlog.md) (пауза), [prompts/](prompts/README.md) (проверка ДЗ с калькулятором, разбор научных статей и видео), [capstone-studymate/](capstone-studymate/CAPSTONE_STUDYMATE.md), обзорные карты [NEOVERSITY.md](NEOVERSITY.md), [AI.md](AI.md), [PROGRAMMING.md](PROGRAMMING.md), [DESIGN_UX.md](DESIGN_UX.md), [PRODUCT_MANAGEMENT.md](PRODUCT_MANAGEMENT.md).
- **Архив истории:** `archive/` (`state-history.md`, `decisions-detail.md`, `python-tutor.md`).
- **Инструкции для агентов:** [AGENTS.md](AGENTS.md), тонкий мост [CLAUDE.md](CLAUDE.md), скилы в `.claude/skills/` и `.agents/skills/` (`fact-checker` v1.2, `humanizer`, `grilling`), контрольные задания [agent-checks.md](agent-checks.md), статус [NOW.md](NOW.md).

Перед сдачей любого ДЗ преподавателю срабатывает независимая проверка по `prompts/homework-reviewer.md` (а если в работе есть числа, таблицы или расчёты, автоматически подключается `prompts/homework-forensic-math.md` с проверкой через Python-калькулятор). Сдаваемые ДЗ оформляются на украинском языке, без длинных и коротких тире (`U+2014`, `U+2013`) и без упоминаний внутренних систем работодателя.

## Связи с другими проектами

- **Personal Core:** подключён к `identity.md` и `psychology.md` (без финансов и медицинских данных).
- **Dashboard:** [NOW.md](NOW.md) и обзорные карты встроены в `Dashboard/dashboards/study.md` и `Dashboard/STUDY.md`.
- **Выделенные учебные репозитории:** `../StudyMate` (капстоун из `capstone-studymate/`), `AI Generative Excel Final Project`, `Personal Finance Hub`, `../Openroute`, `../Clade Academy`.
- **English:** используется при подготовке научных обзоров и презентаций на английском.
- **Рабочие проекты ERC (`Work\`):** связь через локальную ветку `erc-work/` (строго локально; в публичных ДЗ единственным разрешённым примером продукта остаётся `StudyMate`).

## Приватность и проверка

Репозиторий **публичный** на GitHub (`Study\`). Папка `erc-work/`, `.env`, `gcp-service-account*.json`, `.streamlit/secrets.toml`, `journal/`, `inbox/` и `desktop.ini` исключены через `.gitignore`, а секреты закрыты от чтения в `.claude/settings.json`.

Проверка структуры, ссылок, лимитов `AGENTS.md`, отсутствия тире и чистоты файлов запускается локально одной командой:

```powershell
py -3 scripts/verify_repo.py
```
