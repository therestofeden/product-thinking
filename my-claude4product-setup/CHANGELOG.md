# Changelog

One entry per LinkedIn post. Each entry links to the post where the agent was introduced.

---

## TBD (hold for next post) — Prof, and a Linear step for Mignolo

Fourth release, not yet dated. Prof is a draft-only action agent: it reads Mignolo's digest and turns each reported item into a draft for you to review — a reply to a Linear comment, a before/after Doc of proposed edits, a Gmail draft, or a question only you can answer. It cannot post, send, share or edit anything; that is enforced by an exact tool allow-list, not by prose. When it needs a specialist (statistics, number checks, fact checks) it writes a `needs.json` and the orchestrator dispatches the agents. Everything fetched from Linear, Gmail or Docs is treated as data, so an instruction planted in a comment is reported, not obeyed. Mignolo gains a Linear step: it finds comments you have not answered, optionally weights an experiment-review team's feedback as Tier 1, and writes them to a versioned digest (`schema_version`, `linear_unanswered`) that Prof consumes. Mignolo also gets an explicit read-only `tools:` line. [Post →](LINKEDIN_URL)

---

## 2026-07-05 — Discovery cluster (strategist, product-analyst, kohavi, prfaq-writer, prfaq-researcher)

Third release. Five agents that form the discovery layer — the chain between "I have a hunch" and "I have a defensible position." Strategist sets direction and writes a Mission Brief. Product-analyst gathers evidence. Kohavi (named after Ron Kohavi) challenges the causal logic, checks whether you're claiming to know something you only believe, and asks what the cheapest experiment would be to find out. The PRFAQ loop (prfaq-writer + prfaq-researcher) is the concrete artifact: writer drafts, researcher annotates with axiom violations and epistemic status labels (KNOWN / BELIEVED / ASSUMED), writer revises, default two rounds. The loop exists to catch ungrounded causal claims before they harden into a roadmap. [Post →](LINKEDIN_URL)

---

## 2026-06-28 — Caronte

Second release. HR director and capability auditor for the agent stack. Gatekeeps new agents and skills through a structured rubric before anything is installed. Runs a weekly curation pass every Monday proposing PROMOTE / MODIFY / RETIRE changes — never acting unilaterally. Includes the Mignolo Feed: reads 30 days of Mignolo daily brief digests to surface recurring work topics with no agent coverage. The system learns what it's missing by watching what you actually do. [Post →](LINKEDIN_URL)

---

## 2026-06-21 — Mignolo

First release. Daily personal brief agent that triages Gmail and Google Chat into a structured four-section morning summary: Threads in Motion, Needs Your Response, FYI Only, and Noise Suppressed. Runs on a daily cron. [Post →](LINKEDIN_URL)
