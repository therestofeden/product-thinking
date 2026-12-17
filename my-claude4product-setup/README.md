# my-claude4product-setup

I've been building a Claude Code setup for PM work — a team of specialised agents that handle research, writing, data analysis, experimentation design, and a daily personal brief. This folder is the public version of that setup, released incrementally alongside a LinkedIn series.

Each post introduces one agent. You can drop the files directly into your own Claude Code configuration with minimal edits.

---

## The stack

A team of named agents, each with a defined role, wired together through a shared dispatcher. The system covers product discovery, spec writing, data analysis, experiment design, audience adaptation, and personal productivity. Caronte (the HR director) maintains the org chart and curates the roster weekly — including a feedback loop from Mignolo's daily briefs.

## Org chart

→ [org-chart.md](org-chart.md) — functional clusters, delivery flow, and a full agent reference table

## Agent files

→ [agents/](agents/) — one `.md` file per agent, released one per post

Each file is a Claude Code agent definition. To use one: place it in `.claude/agents/` inside your project (or `~/.claude/agents/` for global use), fill in the `{{PLACEHOLDER}}` values, and invoke it from Claude Code.

| Agent | What it does | Released |
|---|---|---|
| [mignolo](agents/mignolo.md) | Daily personal brief — triages Gmail and Google Chat into a structured morning summary | 2026-06-21 |
| [caronte](agents/caronte.md) | HR director — gatekeeps new agents and skills, curates the stack weekly, surfaces capability gaps from Mignolo's briefs | 2026-06-28 |
| [strategist](agents/strategist.md) | Mission setter — turns a raw request into a Mission Brief, sets priorities, decides which agents run next | 2026-07-05 |
| [product-analyst](agents/product-analyst.md) | Research and validation — gathers evidence before the team commits to a direction | 2026-07-05 |
| [kohavi](agents/kohavi.md) | Causal integrity — designs experiments, challenges causal claims, writes rigorous EDDs. Named after Ron Kohavi | 2026-07-05 |
| [prfaq-writer](agents/prfaq-writer.md) | PRFAQ drafting and revision — writes mechanism-level press releases and responds to researcher critique | 2026-07-05 |
| [prfaq-researcher](agents/prfaq-researcher.md) | PRFAQ critic — annotates drafts with evidence-grounded challenges, flags axiom violations, never rewrites | 2026-07-05 |
| [prof](agents/prof.md) | Draft-only action agent — turns what Mignolo reports (unanswered Linear comments, Tier 1 threads) into drafts you review. Never posts, sends or edits anything | TBD (hold for next post) |

## Changelog

→ [CHANGELOG.md](CHANGELOG.md)
