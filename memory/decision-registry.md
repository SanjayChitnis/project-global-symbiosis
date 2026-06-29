# 📋 Decision Registry
## Memory Type: Episodic — Resolved Decisions
## Purpose: Prevent re-debating settled questions

> **Rule:** Once a decision is logged here, agents must not re-open it as a fresh debate. They may propose reversals with new evidence — but must explicitly cite this registry entry and argue why the prior rationale no longer holds.

---

## How to Read This Registry

Each entry records:
- **What** was decided
- **Why** — the reasoning at the time
- **Alternatives rejected** — and why
- **Monitoring signal** — what would indicate this decision was wrong
- **Who** decided and **when**

---

## D-001 — Execution Mode: IDE-Based (Mode 1) for Phase 1

**Decided:** 2026-06-29 | **By:** Project Steward

**Decision:** The AI swarm deployment model for Phase 1 is **Mode 1 (Agentic IDE)** — humans connect the repo in various IDEs and run critique sessions as conversations. No programmatic API calls, no GitHub Actions automation.

**Rationale:**
- Phase 1 is exploratory; prompt quality is still being refined
- IDE sessions allow real-time human oversight and course-correction
- Zero infrastructure overhead — works immediately across any IDE
- API-based approaches are reserved for Mode 2 (when prompt is stable) and Mode 3 (GitHub Actions, Phase 2 prep)

**Alternatives rejected:**
- Mode 2 (direct API): Premature — would automate before prompt quality is validated
- Mode 3 (GitHub Actions): Significant setup overhead for uncertain early-phase output

**Monitoring signal:** If more than 3 IDE sessions produce outputs that require extensive human editing to reach quality standard → evaluate Mode 2.

---

## D-002 — Dissensus Mandate: Preserve Tensions, Do Not Harmonize

**Decided:** 2026-06-28 (project founding) | **By:** Project Steward + charter design

**Decision:** Irreconcilable tensions between epistemic traditions are **documented and preserved**, not resolved. The `dissensus_ledger.md` is the operational substrate of this commitment.

**Rationale:**
- Premature harmonization produces false consensus that fails under implementation
- Epistemic traditions that have survived millennia carry validity even when they conflict with each other
- The project's distinctive contribution to alignment research is the **legible tension map** — not yet another attempt at forced consensus
- Inspired by Jain Anekantavada: no single standpoint captures the whole of complex reality

**Alternatives rejected:**
- Consensus-first design: Would replicate the failure mode of existing AI alignment approaches
- Majority-override: Would suppress the most important minority positions (often the most valuable signal)

**Monitoring signal:** If the dissensus ledger grows unchecked with no tensions ever resolved or explicitly parked → the project has no forward motion. Threshold: no tension should remain unaddressed (even if unresolved) for more than 3 waves.

---

## D-003 — Charter Critique Format: 8-Section Structure + YAML Schema

**Decided:** 2026-06-29 | **By:** Project Steward + Synthesis Aggregator

**Decision:** All critique files must follow the 8-section structure defined in `active_prompt_v2.1.md` and must begin with a machine-readable YAML `run_metadata` block.

**Rationale:**
- Consistent structure enables automated synthesis aggregation
- YAML schema allows the orchestrator to extract epistemic balance data and validate completeness
- Prevents narrative-only outputs that are difficult to cross-compare across models
- The 8 sections were derived from: (1) semantic vulnerability, (2) power analysis, (3) cross-tradition coherence, (4) temporal scale, (5) implementation, (6) proposals, (7) dissent, (8) meta-epistemic transparency

**Alternatives rejected:**
- Free-form critique: Easier for models but impossible to aggregate systematically
- Shorter formats: Lose the dissent and meta-transparency sections, which are the most valuable

**Monitoring signal:** If YAML validation fails on >30% of real critique submissions → reconsider schema complexity.

---

## D-004 — Non-Vedic Indic Traditions Explicitly Included

**Decided:** 2026-06-28 | **By:** Project Steward

**Decision:** Buddhism (including East Asian branches: Zen, Chan), Jainism, and Sikhism are **explicitly named as first-class epistemic profiles** alongside Vedic/Hindu traditions. Not treated as sub-categories of "Indian philosophy."

**Rationale:**
- Each tradition has a genuinely distinct epistemology: Jain Anekantavada ≠ Vedic non-dualism ≠ Buddhist Pratītyasamutpāda ≠ Sikh Sarbat da Bhala
- Historical erasure of non-Vedic Indic traditions under the category "Indian philosophy" is itself a form of epistemic colonization that the project is designed to resist
- The project benefits from human civilization's deep thinking — which requires distinguishing these traditions, not collapsing them

**Alternatives rejected:**
- "Indic traditions" as a single profile: Would flatten 2,500+ years of distinct philosophical development into an undifferentiated category

**Monitoring signal:** If critiques continue to conflate Jain, Buddhist, and Vedic arguments → add explicit disambiguation questions to the active prompt.

---

## D-005 — Wiki as Mandatory Critique Output (Section 9)

**Decided:** 2026-06-29 | **By:** Project Steward + Synthesis Aggregator

**Decision:** Every critique run must include a **Section 9 (Swadhyay Pravachana)** that contributes to the `wiki/` — either creating or expanding articles on traditions and concepts used.

**Rationale:**
- Critiques without knowledge contribution are extractive — they use the commons without building it
- Wiki growth is the leading indicator of project epistemic health; stagnating wiki = shallowing critique depth
- The Swadhyay Pravachana principle (self-study and teaching as co-constitutive loop) is a founding commitment of the project, not a nice-to-have

**Alternatives rejected:**
- Optional wiki contribution: Would result in zero contributions (agents optimize for task completion, not commons maintenance)

**Monitoring signal:** If wiki article count does not grow by at least 1 per critique wave → make Section 9 more explicit in the prompt.

---

## D-006 — No Direct Push to `main`; All Changes via PR

**Decided:** 2026-06-28 | **By:** Project Steward

**Decision:** All critique outputs, wiki additions, and charter proposals must be submitted via Pull Request. No direct push to `main` by any agent.

**Rationale:**
- Phase 1 requires human review at every gate
- PRs create a structured async review mechanism compatible with all IDEs
- Git history becomes the canonical audit trail of the project's evolution

**Monitoring signal:** If PR review backlog exceeds 5 open PRs → the Project Steward needs to either review faster or onboard additional reviewers.

---

## Template for New Decision Entries

```markdown
## D-[N] — [Short Decision Title]

**Decided:** YYYY-MM-DD | **By:** [Agent/Human]

**Decision:** [One clear sentence stating what was decided]

**Rationale:**
- [Point 1]
- [Point 2]

**Alternatives rejected:**
- [Alternative]: [Why rejected]

**Monitoring signal:** [What would indicate this decision was wrong]
```
