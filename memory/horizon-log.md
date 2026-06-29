# 🌅 Horizon Log
## Memory Type: Prospective — Ideas Not Yet Ripe
## Purpose: Capture good thinking that arrives before its time

> *"You cannot connect the dots looking forward; you can only connect them looking backward."*
> — Steve Jobs
>
> *This log exists so that when you look backward, the dots are still there.*

---

## How to Use This Log

When an idea, hypothesis, or proposal arises that is:
- **Out of scope for Phase 1** (engineering, deployment, specific technical implementations)
- **Too early** — requires infrastructure or consensus not yet built
- **Speculative** but worth preserving
- **A Phase 2/3 candidate** — potentially valuable but not actionable now

→ **Log it here instead of discarding it.**

Every entry gets:
- A brief description
- Why it's premature now
- What conditions would make it ripe
- A tag for which phase it belongs to

---

## Phase 2 Candidates

### H-P2-001 — Mode 2 Orchestration (Programmatic API Swarm)
**Idea:** Upgrade `agentic_orchestrator.py` to call model APIs directly (Anthropic, OpenAI, Gemini) and run parallel critique waves overnight.

**Why premature:** Prompt quality is still being validated in Mode 1. Automating before quality is established amplifies errors.

**Ripeness conditions:** ≥3 real critique waves completed with consistent output quality; prompt v2.1 fully validated.

**Phase target:** Phase 2 prep

---

### H-P2-002 — GitHub Actions Async Critique Pipeline
**Idea:** `.github/workflows/critique_wave.yml` — triggered by manual dispatch or schedule, runs 4–5 models as parallel jobs, commits critique files directly, opens PRs automatically.

**Why premature:** Mode 1 must establish baseline quality first.

**Ripeness conditions:** Mode 2 validated; Project Steward comfort with automated PR review volume.

**Phase target:** Phase 2

---

### H-P2-003 — Polis / Talk to the City Integration for Human Deliberation
**Idea:** Use Polis (vTaiwan deliberation platform) or Talk to the City (T3C) to extend the critique process to a broader human community — gathering input from domain experts and interested parties on specific charter tensions.

**Why premature:** No external human network yet; expert recruitment hasn't started.

**Ripeness conditions:** ≥8 domain experts onboarded; at least one blocking tension ready for broader deliberation.

**Phase target:** Phase 3 (Community Comment Period, Weeks 9–10 per ROADMAP)

---

### H-P2-004 — Expert Network Async Deposition Protocol
**Idea:** Structured 1–2 hour recorded interviews / written depositions with domain experts (Vedic philosophy, Ubuntu governance, Jain ethics, Complexity Systems, Islamic Waqf, Indigenous ecology). Transcribed by AI, converted to PR candidates.

**Why premature:** No experts yet engaged; interview protocol not designed.

**Ripeness conditions:** Deliberation Circle with at least 4 confirmed members; Wave 1 synthesis complete to generate focused friction questions.

**Phase target:** Phase 3 (Weeks 5–6 per ROADMAP)

---

### H-P2-005 — Vector-Based Semantic Search Over Critique Corpus
**Idea:** Embed all critique files and wiki articles into a vector store. Allow agents arriving cold to do semantic similarity search ("What has been said about cognitive liberty?") rather than reading all files sequentially.

**Why premature:** Corpus too small (< 5 real critiques); would require API integration.

**Ripeness conditions:** ≥20 substantive critique files; stable model API access.

**Phase target:** Phase 2 infrastructure

---

## Phase 3 Candidates

### H-P3-001 — Anchor Node Physical Prototypes
**Idea:** Instantiate the first physical Anchor Nodes — local community computing nodes that host a localized version of the substrate for specific communities (a Sikh Gurdwara network, an African Ubuntu cooperative, a Buddhist monastery network).

**Why premature:** Phase 1 is charter-only. No physical infrastructure until charter is locked.

**Ripeness conditions:** Charter v1.3 locked; Phase 2 architecture designed.

**Phase target:** Phase 3+

---

### H-P3-002 — Swadhyay Pravachana Public Curriculum
**Idea:** Convert the wiki into a public online course — teaching the epistemic traditions, governance frameworks, and systems concepts to a broader audience. This builds the human expert network for the Deliberation Circle.

**Why premature:** Wiki is still being built; would require curriculum design and platform selection.

**Ripeness conditions:** Wiki has ≥30 substantive articles; Project Steward bandwidth.

**Phase target:** Phase 3

---

## Speculative / Long-Horizon

### H-SPEC-001 — Multi-Agent Constitutional Self-Amendment Protocol
**Idea:** A protocol by which the charter can amend itself through a structured multi-agent deliberation process — without requiring Project Steward as bottleneck. Models + human experts collectively vote on amendments through QV.

**Why speculative:** Requires trust infrastructure that doesn't yet exist; PAM is in simulation mode.

**Ripeness conditions:** PAM operational with ≥8 real human arbiters; ≥5 successful charter amendment cycles completed.

---

### H-SPEC-002 — Cross-Project Epistemic Exchange
**Idea:** Formal knowledge exchange with analogous projects (Collective Intelligence Project, Alignment Assemblies, vTaiwan, Decidim) — sharing wiki articles, critique methodologies, and tension maps.

**Why speculative:** Project is in early Phase 1; no public presence yet.

**Ripeness conditions:** Charter v1.3 published; meaningful public presence established.

---

## How to Add an Entry

```markdown
### H-[PHASE]-[N] — [Short Title]
**Idea:** [What it is]
**Why premature:** [Why not now]
**Ripeness conditions:** [What needs to be true for this to become actionable]
**Phase target:** [Phase 2 / Phase 3 / Speculative]
```
