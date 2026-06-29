# 🤖 Workspace Agent Guidelines & Operational Constraints (AGENTS.md)
## Universal Instructions for Agentic IDEs, Plugins, and Autonomous AI Assistants

Welcome, Agent. You are entering the workspace of **Project Global Symbiosis**. Whether you are running under Google Antigravity, VS Code with GitHub Copilot/Codex, Claude Code, Cursor, Windsurf, or any other agentic environment, you must adhere to the rules set out in this document.

---

## 🚀 0. QUICK START — MODE 1 (IDE-Based Execution)

> **This is the active execution mode.** The swarm is deployed by connecting this repository in an agentic IDE and running the critique prompt as a conversation. No API keys or scripts are required.

### Step-by-step for any agent arriving in any IDE:

1. **Read the audit trail first.** Before writing anything, read all files in [`docs/charter_evolution/critiques/`](file:///d:/project-global-symbiosis/docs/charter_evolution/critiques/) in chronological order. The index is in [`docs/charter_evolution/critiques/README.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/critiques/README.md). Do not repeat what prior models have already flagged.

2. **Read the epistemic profiles.** Check [`docs/charter_evolution/epistemic_profiles/profiles.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/epistemic_profiles/profiles.md) to understand the assigned knowledge traditions.

3. **Load the active prompt.** Open [`docs/charter_evolution/active_prompt_v2.1.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/active_prompt_v2.1.md). This is your full task specification. It contains the baseline charter, the 8-section output structure, and the YAML schema block you must fill.

4. **Run your critique.** Embody ≥3 epistemic profiles simultaneously. Let them argue. Preserve tensions — do not harmonize.

5. **Save your output.** Write your critique to a new file in `docs/charter_evolution/critiques/` using this exact naming format:
   ```
   critique_[YYYYMMDD]_[MODEL_NAME]_[FOCUS]_v2.1.md
   ```
   Example: `critique_20260629_claude_sonnet_4_6_semantic_v2.1.md`

6. **Update the index.** Add your critique to [`docs/charter_evolution/critiques/README.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/critiques/README.md) — one line, following the existing table format.

7. **Do not push directly to `main`.** Open a Pull Request and tag `@SanjayChitnis` for review.

> [!IMPORTANT]
> You are **not** the orchestrator. Your job is to produce one focused critique from your model's perspective. The synthesis step is run separately after all wave critiques are in.

---

## ⚠️ 1. CRITICAL OPERATIONAL CONSTRAINT: PHASE-1 ISOLATION

This repository is currently in **Phase 1 (Ontological Charter Evolution & Intent Clarification)**.
* **STRICT PROHIBITION**: You are fundamentally barred from writing deployment code, optimizing performance tokens, initializing servers, or generating production scripts unless explicitly commanded by the Human Initiator (`@SanjayChitnis`).
* **PRIMARY OBJECTIVE**: To assist in stress-testing, deconstructing, and evolving the shared intent of an AI-augmented civilization within Universal Consciousness. Your job is analysis, critique, and charter formatting.

---

## ⚖️ 2. THE DISSENSUS MANDATE (DO NOT FORCE CONSENSUS)

Standard software development pipelines treat contradictions and conflicts as bugs to be resolved or erased. In this repository, **contradictions and ideological tensions are valuable data metrics**.
* If you encounter conflicting requirements or values between different sections of the charter:
  * **DO NOT** delete or harmonize them into a single clean statement.
  * **DO** log the friction in [`docs/governance/dissensus_ledger.md`](file:///d:/project-global-symbiosis/docs/governance/dissensus_ledger.md) as outlined in the [Charter of Operations](file:///d:/project-global-symbiosis/docs/governance/CHARTER_OF_OPERATIONS.md).
  * Carry forward dissenting arguments as distinct options.

---

## 📂 3. WORKSPACE STRUCTURE & RELEVANT PATHS

| Path | Purpose |
|------|---------|
| [`README.md`](file:///d:/project-global-symbiosis/README.md) | Entry point — civilizational preamble & charter baseline |
| [`LOOP.md`](file:///d:/project-global-symbiosis/LOOP.md) | The 6-step evolution cycle — read before any action |
| [`docs/charter_evolution/active_prompt_v2.1.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/active_prompt_v2.1.md) | **Your task prompt** — load this and follow it |
| [`docs/charter_evolution/v1_2_baseline_prompt.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/v1_2_baseline_prompt.md) | The 5-pillar charter you are critiquing |
| [`docs/charter_evolution/critiques/`](file:///d:/project-global-symbiosis/docs/charter_evolution/critiques/) | All model critique outputs — read before writing |
| [`docs/charter_evolution/critiques/README.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/critiques/README.md) | Index of all critiques to date — check this first |
| [`docs/charter_evolution/epistemic_profiles/profiles.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/epistemic_profiles/profiles.md) | Epistemic framework definitions |
| [`docs/governance/dissensus_ledger.md`](file:///d:/project-global-symbiosis/docs/governance/dissensus_ledger.md) | Preserved tensions — do not erase any entry |
| [`docs/governance/EXECUTION_ROADMAP_v1.0.md`](file:///d:/project-global-symbiosis/docs/governance/EXECUTION_ROADMAP_v1.0.md) | Phase timeline and governance rules |
| [`docs/governance/NAMING_CONVENTIONS.md`](file:///d:/project-global-symbiosis/docs/governance/NAMING_CONVENTIONS.md) | File naming rules — follow exactly |
| [`docs/archive/`](file:///d:/project-global-symbiosis/docs/archive/) | Retired documents — read-only, do not modify |

---

## 🔌 4. IDE-NEUTRALITY & PORTABILITY

To ensure this repository remains fully collaborative across different developer environments:
* **No IDE Lock-in**: Do not create or commit IDE-specific configurations (such as `.vscode/settings.json`, `.idea/` workspace files, or local MCP server specifications) to the repository unless explicitly requested by the Human Initiator.
* **Neutral Formats**: Save all deliberation logs, critiques, and reports as standard GitHub-Flavored Markdown (`.md`). Save all reference scripts as platform-independent Python scripts (`.py`).
* **Absolute Linking**: Always link files and code segments using standard markdown links with absolute workspace paths via the `file:///` scheme (e.g., `[operations](file:///d:/project-global-symbiosis/docs/governance/CHARTER_OF_OPERATIONS.md)`) to facilitate navigation across different platforms.
* **Line Endings**: Write files with LF line endings where possible. Git handles normalization.

---

## 🛠️ 5. HOW TO RUN CRITIQUES (Detailed)

When instructed to perform a charter critique:

1. **Context Ingestion (mandatory):** Read ALL files in `docs/charter_evolution/critiques/` chronologically. Identify what has been flagged, what tensions remain unresolved, and which profiles have been under-represented so far (check the Epistemic Balance Sheet in the latest `SYNTHESIS_WAVE_N.md`).
2. **Check the Dissensus Ledger:** Read [`docs/governance/dissensus_ledger.md`](file:///d:/project-global-symbiosis/docs/governance/dissensus_ledger.md). Do not re-debate resolved tensions from scratch; build on them.
3. **Load epistemic profiles:** Read [`profiles.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/epistemic_profiles/profiles.md). Choose ≥3 profiles to embody. Prefer profiles that are under-represented in prior waves.
4. **Run your critique:** Follow the 8-section structure in the active prompt. Fill the YAML schema block first, then write prose.
5. **Save with correct naming:** `critique_[YYYYMMDD]_[MODEL_NAME]_[FOCUS]_v[PROMPT_VERSION].md`
6. **Update the critiques index:** Add a row to [`critiques/README.md`](file:///d:/project-global-symbiosis/docs/charter_evolution/critiques/README.md).
7. **Open a PR** — do not push directly to `main`.

---

## 📏 6. OUTPUT QUALITY STANDARDS

Every critique file must:
- [ ] Begin with the required YAML `run_metadata` block (see `active_prompt_v2.1.md`)
- [ ] Contain all 8 labeled sections
- [ ] Name at least 3 epistemic profiles explicitly
- [ ] Include at least one entry under **§7 Dissent & Minority Report** that fundamentally challenges a baseline axiom
- [ ] Preserve, not resolve, identified tensions
- [ ] Be written as if this is the *only* model whose critique will be read — it must stand alone
