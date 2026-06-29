---
name: adversarial-critique-orchestrator
description: Orchestrates multi-epistemic adversarial critiques against the Project Global Symbiosis Charter baseline.
---
# Adversarial Critique Orchestrator Skill

Use this skill to guide the execution of an adversarial critique run. This skill ensures that the agent adopts the correct epistemic postures and output formats without introducing monocultural bias.

## 📋 Prerequisites
1. Ingest [README.md](file:///d:/project-global-symbiosis/README.md) to establish current baseline axioms.
2. Read the active prompt template [active_prompt_v2.1.md](file:///d:/project-global-symbiosis/docs/charter_evolution/active_prompt_v2.1.md).
3. Read the shared dictionary [profiles.md](file:///d:/project-global-symbiosis/docs/charter_evolution/epistemic_profiles/profiles.md).

## 🚀 Execution Steps

### Step 1: Ingest Prior Audits
* Scan `/docs/charter_evolution/critiques/` and `/docs/charter_evolution/proposals/` to find previous run outputs in chronological order.
* Identify which structural tensions were left open, which proposals were debated, and where previous models reached a deadlock.

### Step 2: Multi-Epistemic Simulative Argumentation
* Select at least 3 to 5 epistemic profiles from the profile library.
* Do not attempt to merge the perspectives. Instead, write distinct sections where:
  - Profile A critiques the baseline.
  - Profile B critiques Profile A's assumptions.
  - Profile C exposes the blind spots of both.
* Preserving contradictions is key. If there is a trade-off that cannot be resolved, flag it as an **unresolved tension**.

### Step 3: Format the Output
Generate the critique file with the 8-section layout specified in the refined prompt:
1. Semantic Vulnerability Audit
2. Power & Enforcement Gap Analysis
3. Cross-Tradition Coherence Examination
4. Temporal & Scale Collapse Analysis
5. Implementation Red Flags
6. Cognitive Evolution Proposal (V1.3/V1.4 suggestions)
7. Dissent & Minority Report
8. Epistemic Scaffolding Transparency

### Step 4: Commit and Route
* Save the file to `/docs/charter_evolution/critiques/` with the filename format: `critique_[TIMESTAMP]_[MODEL_NAME]_[FOCUS].md`.
* Identify any issues that need to block consensus and label them `blocks-consensus` in your report summary.
