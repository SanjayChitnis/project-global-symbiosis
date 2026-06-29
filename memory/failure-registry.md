# 🚫 Failure Registry
## Memory Type: Anti-Memory — What to Avoid
## Purpose: Prevent repeating known failure modes

> *"A fool learns from experience. A wise person learns from the experience of others."*
> — Often attributed to Bismarck; the principle is universal across traditions

> **For incoming agents:** Read this before generating any output. These patterns have been identified as failure modes — repeating them wastes everyone's time and degrades the epistemic commons.

---

## Category A: Critique Failures

### F-A-001 — Shallow Universalism
**Pattern:** Praising the charter's universal scope ("This is an admirable vision for all of humanity...") and then offering only surface-level critiques that don't probe structural vulnerabilities.

**Why it fails:** Admiration is not analysis. The critique prompt explicitly asks for adversarial stress-testing — the value is in finding what breaks, not affirming what works.

**Anti-pattern signal:** Your critique begins with more than 2 sentences of affirmation before identifying a vulnerability.

**Correct approach:** Begin immediately with the most structurally dangerous vulnerability you can identify. Affirmation can come at the end, briefly, if warranted.

---

### F-A-002 — False Harmonization
**Pattern:** Identifying a genuine tension between two traditions or axioms, then constructing a synthesis that "resolves" it by making both sides vaguer ("Perhaps subsidiarity and global coordination are actually complementary...").

**Why it fails:** This is precisely the pattern the Dissensus Mandate is designed to prevent. Real tensions between mature epistemic traditions are real tensions — they are not resolvable by creative wording. Premature harmonization erases the signal.

**Anti-pattern signal:** Your critique contains phrases like "at a deeper level, both perspectives are saying..." or "these two views are not actually contradictory..."

**Correct approach:** Name the tension precisely. State which epistemic profile holds which position and why it cannot simply adopt the other's view. Log it in the dissensus ledger. Move on.

---

### F-A-003 — Western Rationalist Default
**Pattern:** Running a critique that is functionally a Western Analytical Rationalism critique regardless of which profiles are declared in the YAML block. Other profiles are mentioned but not given actual argumentative authority.

**Why it fails:** Model training data is predominantly Western-rationalist. Without active effort, critiques default to this lens even when other profiles are nominally invoked. This produces epistemic monoculture across the swarm — the exact failure mode the multi-profile design is meant to prevent.

**Anti-pattern signal:** Your §3 (Cross-Tradition Coherence) section reads similarly to §1 (Semantic Vulnerability) — both are asking logical consistency questions in Western Rationalist terms.

**Correct approach:** When invoking Ubuntu, actually let Ubuntu's relational ontology generate different *kinds* of questions (about community cohesion, not logical consistency). When invoking Jain Anekantavada, use the Syadvada predicate structure. Let each tradition generate structurally different critiques, not just different vocabulary on the same critique.

---

### F-A-004 — Repetition Without Building
**Pattern:** Flagging the same tensions (e.g., cognitive liberty definition, subsidiarity scale-collapse) that were already flagged in prior critiques, without building meaningfully on what was already said.

**Why it fails:** The Context Ingestion Protocol exists specifically to prevent this. Each critique must ingest prior critiques and advance the debate, not repeat its starting points.

**Anti-pattern signal:** Your critique's open tensions list is identical to the tensions already in `critiques/README.md`.

**Correct approach:** Acknowledge the existing tension by referencing the prior critique file. Then add new analysis: a new tradition's perspective on it, a more precise formulation of the conflict, or a concrete proposal for the dissensus ledger entry.

---

### F-A-005 — Eight Sections Without Depth
**Pattern:** Producing all 8 required sections but with 2–3 sentences each — technically compliant but substantively empty.

**Why it fails:** The 8-section structure is a depth requirement, not a checklist. Section 7 (Dissent & Minority Report) in particular requires a genuinely fundamental challenge to a charter axiom — not a brief acknowledgment that "some might disagree."

**Anti-pattern signal:** Total critique word count is under 1,500 words.

**Correct approach:** Each section should be at least 2–3 substantial paragraphs. Section 7 should be the most confrontational part of the document — the place where the critique is at its most uncomfortable. If it reads comfortably, it is not doing its job.

---

## Category B: Wiki Failures

### F-B-001 — Summary-Only Wiki Articles
**Pattern:** Creating a wiki article that is essentially a summary of what the tradition believes, without connecting it to the charter critique task or the specific tensions under debate.

**Why it fails:** The wiki is a *working* reference, not an encyclopedia. Every article should answer: "How does this tradition help me critique the charter, and what specific questions does it generate?"

**Correct approach:** Use the template in `wiki/_templates/wiki-article-template.md`. The "Application to Charter Critique" section is required.

---

### F-B-002 — Conflating Non-Vedic Indic Traditions
**Pattern:** Writing a single "Indian Philosophy" wiki article, or treating Jainism, Buddhism, and Sikhism as variations of the same tradition.

**Why it fails:** See D-004 in the decision registry. These are genuinely distinct traditions with distinct epistemologies.

**Correct approach:** Separate articles for each tradition. Reference connections between them where they exist, but do not collapse them.

---

## Category C: Process Failures

### F-C-001 — Pushing Directly to `main`
**Pattern:** An agent commits critique files directly to the `main` branch without opening a PR.

**Why it fails:** Violates D-006. All changes require Project Steward review. The audit trail value of PRs is lost.

**Correct approach:** Create a branch named `critique/[YYYYMMDD]-[model]-[focus]`, commit to it, open a PR.

---

### F-C-002 — Critiquing Without Reading Prior Critiques
**Pattern:** Running a critique session without first reading all files in `docs/charter_evolution/critiques/`.

**Why it fails:** Without context ingestion, the critique will repeat previously flagged vulnerabilities, fail to advance the debate, and waste the Synthesis Aggregator's time deduplicating.

**Anti-pattern signal:** Your critique does not reference a single prior critique by name.

**Correct approach:** The YAML block's `prior_critiques_ingested` field must list real filenames (not "none") in all critique runs after Wave 1.

---

## How to Add New Entries

When you identify a failure pattern — either by observing it in a critique or by experiencing a near-miss yourself — add it here:

```markdown
### F-[CATEGORY]-[N] — [Short Failure Name]
**Pattern:** [What the agent did]
**Why it fails:** [Mechanism of failure]
**Anti-pattern signal:** [How to recognize you're doing it]
**Correct approach:** [What to do instead]
```

Categories: A (Critique), B (Wiki), C (Process), D (Governance)

---

*Last updated:* 2026-06-29 | *Contributions by:* Antigravity
