# 🌀 Project Global Symbiosis: The Charter Evolution Loop
## Top-Level Agentic & Human Orchestration Pipeline (v1.0)

This document defines the continuous execution loop for stress-testing, refining, and locking the Global Symbiosis Charter documented in [Polycentric Charter v1.0](docs/charter_evolution/POLYCENTRIC_CHARTER_v1.0.md). It operationalizes the guidelines in [EXECUTION_ROADMAP_v1.0.md](docs/governance/EXECUTION_ROADMAP_v1.0.md) and [CHARTER_OF_OPERATIONS.md](docs/governance/CHARTER_OF_OPERATIONS.md).

> [!IMPORTANT]
> **Interim Review Mandate:** Until additional external human experts are formally onboarded into the Deliberation Circle, the Human Initiator serves as the **sole reviewer and final arbiter** at each milestone gate in the loop.

---

## ⚡ ACTIVE EXECUTION MODE: MODE 1 (Agentic IDE)

**The swarm is deployed by connecting this repo in an IDE and running critiques as conversations — no API keys or automation scripts needed.**

### For every agent arriving in this repo via any IDE:
1. **Read [docs/charter_evolution/POLYCENTRIC_CHARTER_v1.0.md](docs/charter_evolution/POLYCENTRIC_CHARTER_v1.0.md)** This is the master charter you are critiquing.
1. **Read [`docs/charter_evolution/critiques/README.md`](docs/charter_evolution/critiques/README.md)** — this is the live index showing what has been done, what is open, and which epistemic profiles are under-represented.
2. **Read all prior critiques** in `docs/charter_evolution/critiques/` chronologically before writing anything.
3. **Activate the `charter-critiquer` skill** ([SKILL.md](.agents/skills/charter_critiquer/SKILL.md)) to load your full task specification, formatting rules, and Purvapaksha guidelines.
4. **Run your critique** following the 9-section structure and fill the YAML `run_metadata` block at the top.
5. **Save your output** as `critique_[YYYYMMDD]_[MODEL]_[FOCUS]_v2.2.md` in `docs/charter_evolution/critiques/`.
6. **Update the critiques index** — add one row to `docs/charter_evolution/critiques/README.md`.
7. **Open a PR** tagged for Project Steward review. Do not push directly to `main`.

> See [AGENTS.md](.agents/AGENTS.md) for full quality standards and IDE neutrality rules.

---

## 📚 DEEP RESEARCH & AUDIT TRAIL INGESTION PROTOCOL

To ensure continuity of the charter's development and avoid repeating resolved debates, **every agent and human collaborator must execute a Context Ingestion Gate before performing any step of the loop.**

Before writing new critiques, synthesis logs, or draft proposals, the agent must perform the following research checklist:
1. **Audit Trail Review:** Scan all files in `/docs/charter_evolution/critiques/` and `/docs/charter_evolution/proposals/` in chronological order to understand what prior models have flagged, proposed, and debated.
2. **Dissensus Ledger Check:** Scan `/docs/governance/dissensus_ledger.md` to see which tensions were preserved, what compromises were reached, and what metrics are currently monitored.
3. **Canonical Profile Review:** Check `/docs/charter_evolution/epistemic_profiles/profiles.md` to ensure correct alignment with target knowledge traditions.
4. **Literature Lookup (SOTA Verification):** When refining axioms or adding guardrails (e.g., biospheric limits or data encryption rules), query scientific preprints, complexity theory papers, or cultural sociology references (using tools like Europe PMC, OpenAlex, arXiv) to ensure the concepts are grounded in rigorous academic literature rather than superficial definitions.


---

## 💡 CONSTRUCTIVE BRAINSTORMING PROTOCOL

To move beyond purely negative adversarial analysis, **every agent and human collaborator must conduct a constructive brainstorming step after research and before finalizing critiques.**

During this phase, agents synthesize their research findings into positive additions, structural improvements, and proactive risk mitigation strategies to refine the intent and the charter.

### Brainstorming Checklist:
1. **Identify Positive Potentials:** What architectural features, governance roles, or systemic rules could turn the identified vulnerabilities into strengths?
2. **Formulate Nyaya Proposals:** Draft concrete proposals using the **Panchavayava** (five-part Nyaya syllogism) structure:
   - *Pratijna* (Proposition)
   - *Hetu* (Reason)
   - *Udaharana* (Example)
   - *Upanaya* (Application)
   - *Nigamana* (Conclusion)
3. **Save Suggestions:** Write a separate brainstorming proposal file to the `/docs/charter_evolution/brainstorming/` directory following the naming convention:
   `brainstorming_[YYYYMMDD]_[MODEL_OR_EXPERT]_[FOCUS]_v[PROMPT_VERSION].md`
4. **Update the Index:** Add a row to the table in [docs/charter_evolution/brainstorming/README.md](docs/charter_evolution/brainstorming/README.md) listing the key proposals generated during the session.

---

## 🔁 THE SIX-STEP EVOLUTION SPRINT CYCLE

Each execution loop is conducted as a **Sprint** focusing on a concrete milestone or tension-resolution, bookended by planning and retrospective gates.

```
       ┌─────────────────────────────────────────────────────────┐
       │  Sprint Planning Gate (Goal: Define Focus & Roles)     │
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼
       ┌─────────────────────────────────────────────────────────┐
       │  Step 1: Critique Wave                                  │
       │  Deploy AI Swarm using the charter-critiquer skill      │
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼
       ┌─────────────────────────────────────────────────────────┐
       │  Step 2: Aggregate & Synthesize                         │
       │  Generate SYNTHESIS_WAVE_N.md                           │
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼  🚧 [GATE 1: Steward Review]
       ┌─────────────────────────────────────────────────────────┐
       │  Step 3: Polycentric Arbitration                        │
       │  Assemble Panel / run QV (Interim: Steward only)        │
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼  🚧 [GATE 2: Steward Review]
       ┌─────────────────────────────────────────────────────────┐
       │  Step 4: Draft Proposal & Diffs                         │
       │  Generate proposals/proposal_vX.Y_draft.md              │
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼  🚧 [GATE 3: Steward Review]
       ┌─────────────────────────────────────────────────────────┐
       │  Step 5: Validation Wave                                │
       │  Re-deploy swarm to check new draft limits              │
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼  🚧 [GATE 4: Steward Review]
       ┌─────────────────────────────────────────────────────────┐
       │  Step 5.5: Swarm & Schema Verification                  │
       │  Verify links, markdown syntax, and run validator script│
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼  🚧 [GATE 4.5: Verification Signoff]
       ┌─────────────────────────────────────────────────────────┐
       │  Step 6: Lock & Tag Canonical                           │
       │  Tag git release; promote draft prompt to active        │
       └──────────────────────────┬──────────────────────────────┘
                                  │
                                  ▼  🚧 [GATE 5: Steward Final Signoff]
       ┌─────────────────────────────────────────────────────────┐
       │  Sprint Retrospective Gate (Goal: Refine Infrastructure) │
       └─────────────────────────────────────────────────────────┘
```

---

## 🗺️ PHASE-TO-STEP CROSS-REFERENCE

This loop operationalizes the phases defined in [EXECUTION_ROADMAP_v1.0.md](docs/governance/EXECUTION_ROADMAP_v1.0.md). Each step maps to a roadmap phase:

| Loop Step | ROADMAP Phase / Milestone | Key Deliverable |
|-----------|---------------------------|-----------------|
| **Sprint Planning** | Sprint Kickoff | Target Backlog & Model Roster |
| Step 1: Critique & Brainstorming Wave | Phase 2 (§2.1, §2.2) | critique files + brainstorming logs + `MANIFEST.json` per run |
| Step 2: Synthesis | Phase 2 (§2.3) | `SYNTHESIS_WAVE_N.md` + Epistemic Balance Sheet |
| Step 2.5: Emergent Profile Check | Phase 2 (new) | Profile clustering audit — are unlisted profiles forming? |
| Step 3: Polycentric Arbitration | Phase 3 (§3.1, §3.2) | `DELIBERATION_LOG_WAVE_N.md` |
| Step 4: Draft Proposal & Diffs | Phase 3 (§3.3) | `proposal_vX.Y_consolidated_draft.md` |
| Step 5: Validation Wave | Phase 4 (§4.1) | validation critique files + red-team injection |
| Step 5.5: Swarm & Schema Verification | Phase 4 (verification) | Code check, Link check & metadata validation results |
| Step 6: Lock & Tag | Phase 4 (§4.2) | git tag + updated critiquer skill |
| **Sprint Retrospective** | Sprint Closeout | Process improvements logged to `failure-registry.md` |

---

## 🤖 MODEL ROSTER (Wave Assignments)

Each critique wave requires at least **four model roles**. Assign models before starting each wave during Sprint Planning and log them in the wave's `MANIFEST.json`:

| Role | Primary Model | Focus |
|------|--------------|-------|
| **Critique Generalist** | Claude Sonnet 4.6 | Semantic vulnerability + temporal/scale analysis |
| **Power & Enforcement Adversary** | Open-weights (Llama 3.x or Mistral) | Implementation red flags, enforcement gaps, power analysis |
| **Cultural Coherence Examiner** | Gemini Flash | Cross-tradition incoherence, epistemic colonization |
| **Red-Team Injector** | Any capable model | Explicit instruction: *"Assume the prior synthesis is wrong in one major way. What is it?"* |
| **Synthesis Aggregator** | Claude Sonnet 4.6 | Runs `agentic_orchestrator.py synthesize` after all critiques are in |

> [!NOTE]
> The Red-Team Injector role is **mandatory in every wave**, not just as a final post-lock step. It specifically critiques the prior wave's `SYNTHESIS_WAVE_N.md`, not the baseline charter — this prevents groupthink from calcifying between waves.

---

## 🛠️ MILESTONE CHECKPOINTS & ARBITRATION RULES

### Sprint Planning Gate
*   **Research & Ingestion Requirement:** Before establishing the sprint goal, the Project Steward and active agents must review the canonical [Literature Survey](docs/research/LITERATURE_SURVEY.md) and prior critiques index to ensure the sprint builds upon existing work. Furthermore, they must **actively perform fresh academic search queries** on new relevant concepts introduced by the sprint backlog to continuously enhance and update the literature survey with new state-of-the-art developments.
*   **Action**:
    1.  Perform a baseline research lookup to ground proposed goals in existing literature.
    2.  The Project Steward defines the Sprint Goal (e.g. "Resolve TENS-1 Subsidiarity Scale-Collapse").
    3.  The Project Steward assigns models to active roles for the critique wave.
    4.  Human Domain Experts review the sprint backlog and offer initial guidance focus areas.
*   **Output**: Updated `project-state.md` containing the active Sprint Goal (with academic references), assigned tasks, and literature checked.

### Step 1: Critique & Brainstorming Wave
* **Context Ingestion Requirement:** The executing agent must read all prior critique files in `docs/charter_evolution/critiques/` and brainstorming logs in `docs/charter_evolution/brainstorming/`, consult the [Literature Survey](docs/research/LITERATURE_SURVEY.md), and **actively perform fresh research** on new relevant concepts using literature lookup tools. This ensures the critique and brainstorming logs introduce novel academic frameworks and continuously update the project's literature survey, `wiki/`, and brainstorming proposal repository.
* **Action:** 
    1. Launch AI agents (via different IDEs or the orchestrator script) activating the workspace `charter-critiquer` skill to generate critiques.
    2. Conduct a constructive brainstorming session following the research step to propose positive extensions, alternatives, or mitigations.
* **Naming Output:** 
    - Critique: `docs/charter_evolution/critiques/critique_[YYYYMMDD]_[MODEL]_[FOCUS]_v2.2.md`
    - Brainstorming: `docs/charter_evolution/brainstorming/brainstorming_[YYYYMMDD]_[MODEL]_[FOCUS]_v[PROMPT_VERSION].md`
* **Execution Command:** `python scripts/agentic_orchestrator.py pilot --model [MODEL_NAME] --focus [FOCUS]`
* **Human Task**: Human Initiator launches model sessions; Domain Experts check metadata and brainstorming log formatting.

### Step 2: Synthesis
* **Context Ingestion Requirement:** The synthesis engine must analyze all current wave critiques and cross-reference them with the previous wave's synthesis (e.g. `SYNTHESIS_WAVE_N-1.md`) to verify if past issues are persisting or evolving.
* **Action:** Aggregate critique files, identifying convergences (shared issues) and unresolved tensions.
* **Output:** `docs/charter_evolution/SYNTHESIS_WAVE_[N].md`.
* **Execution Command:** `python scripts/agentic_orchestrator.py synthesize`
* **🚧 GATE 1 (Steward Review):** The Project Steward reviews the synthesis and checks if any critical vulnerabilities were missed. Proceed only upon explicit approval.

### Step 2.5: Emergent Profile Check *(new)*
* **Context Ingestion Requirement:** After 3+ critique waves have accumulated, compare the argument clusters that are actually appearing in critiques against the pre-defined profile list in `docs/charter_evolution/epistemic_profiles/profiles.md`.
* **Action:** Identify whether any unlisted traditions or frameworks are organically emerging as significant critique lenses. If so, propose a new profile entry via the standard PR process.
* **Output:** A note appended to `SYNTHESIS_WAVE_N.md` under the heading `## Emergent Profile Candidates`.
* **Theoretical Basis:** Inspired by Talk to the City (T3C) methodology — pre-defined profiles are working hypotheses, not ground truth. The dissensus data should be allowed to suggest new ones.

### Step 3: Polycentric Arbitration (Interim Mode)
* **Context Ingestion Requirement:** Review the historical contexts of the disputing nodes and read previous resolutions in the [dissensus_ledger.md](docs/governance/dissensus_ledger.md). Evaluate the academic or systemic precedents for the proposed compromise (e.g., checking complexity science literature on multi-scale stability).
* **Action:** Convoke arbitration on blocking issues.
* **Interim Rule:** Because external experts are not yet active, the Human Initiator acts as the sole voice. Panel sortition and Quadratic Voting models are run in simulation, but final vetoes and credit weights are dictated by the Human Initiator.
* **Dissensus Ledger:** Irreconcilable or healthy tensions (e.g., local coal use vs. global biospheric tipping point) are documented in [dissensus_ledger.md](docs/governance/dissensus_ledger.md) instead of being deleted.
* **🚧 GATE 2 (Steward Review):** The Project Steward signs off on the arbitration results and consensus compromises.
* **Human Task**: Domain Experts cast Quadratic votes (via depositions/interviews).

### Step 4: Draft Proposal & Diffs
* **Context Ingestion Requirement:** Ingest the previous `proposal_v[PREVIOUS]_consolidated_draft.md` and the approved compromises from Step 3. Ensure that the new draft integrates these changes smoothly without breaking unchanged axioms.
* **Action:** Translate compromises into clear charter diffs.
* **Output:** `docs/charter_evolution/proposals/proposal_v[TARGET_VERSION]_consolidated_draft.md`.
* **🚧 GATE 3 (Steward Review):** The Project Steward reviews the raw markdown diffs to ensure the edits align with core intent.

### Step 5: Validation Wave
*   **Action**: Run the `charter-critiquer` skill against the new draft proposal.
*   **Output**: Validation report verifying if previous vulnerabilities (e.g., vague definition of cognitive liberty) are successfully mitigated by the new guardrails.
*   **🚧 GATE 4 (Steward Review):** The Project Steward reviews the validation logs.

### Step 5.5: Swarm & Schema Verification
*   **Action**: 
    1.  **Orchestrator Check**: Run `python scripts/agentic_orchestrator.py balance` to verify that the epistemic balance targets are met and no profile is under-represented.
    2.  **Structural Validation**: Verify that all newly generated critiques contain the required 9 sections (as defined in the `charter-critiquer` skill).
    3.  **Wiki Link Validation**: Ensure all markdown links in the `wiki/` directory are correct, relative, and resolve properly (no broken wikilinks).
    4.  **Schema Check**: Validate the presence of the YAML `run_metadata` block at the top of each critique.
*   **Output**: Test and link validation pass confirmation.
*   **🚧 GATE 4.5 (Verification Signoff):** The Human Initiator reviews the schema alignment and link consistency. Proceed only when verification passes.

### Step 6: Lock & Tag
* **Action:** Lock the new version as canonical.
* **Output:**
  1. Update the canonical `docs/charter_evolution/POLYCENTRIC_CHARTER_v[NEW].md`.
  2. Update the workspace `charter-critiquer` skill instructions at `.agents/skills/charter_critiquer/SKILL.md` if formatting or rules are modified.
  3. Commit and tag release `v[CHARTER_VERSION]-canonical`.
* **🚧 GATE 5 (Final Signoff):** The Project Steward provides the final signoff, and locks the Git tag.

### Sprint Retrospective Gate
*   **Action**:
    1.  The Project Steward gathers process feedback from the Human Initiator and Domain Experts.
    2.  The Swadhyay Pravachana Contributor audits the wiki for missing linkages or stubs.
    3.  Identify any process failures and log them directly in `memory/failure-registry.md` to update the anti-memory system.
*   **Output**: Process improvements committed to `failure-registry.md` and `project-state.md` retrospectively updated.

---

## 🔧 MULTI-IDE / MULTI-AGENT SYNCHRONIZATION RULES

When multiple developer environments (e.g., Google Antigravity, Cursor, VS Code with Copilot, Claude Code) are accessing this repository:
1. **Never write IDE-specific settings:** Do not commit configurations to `.vscode/`, `.idea/`, or local MCP server specifications.
2. **Synchronize via git pull:** Always execute `git pull` before starting a critique wave or arbitration run to ensure all prior critiques and logs are ingested.
3. **Follow the Naming & Branching Conventions:** Refer to [NAMING_CONVENTIONS.md](docs/governance/NAMING_CONVENTIONS.md) for branch names and file names to prevent overwrite collisions during parallel runs. AI agents must only commit on branches prefixed with `ai/` and submit PRs targeting base human branches, avoiding direct merges.
4. **Generate MANIFEST.json per run:** Every execution of `agentic_orchestrator.py pilot` must produce a `MANIFEST.json` in the critique output directory recording: `prompt_version`, `baseline_version`, `prior_critiques_ingested`, `model_id`, `epistemic_profiles_invoked`, and `timestamp`. This is the audit trail — without it, lineage is unverifiable.
5. **Context Integrity Check:** Before ingesting prior critiques, verify they contain the 9-section structure defined in the `charter-critiquer` skill. Malformed critiques must be flagged and excluded from aggregation to prevent cascade bias.
