# 🚀 Human Contributor Onboarding Guide (ONBOARDING.md)
## Welcome to Project Global Symbiosis

Welcome, collaborator. This guide helps you set up your local environment, understand your role, select the right AI-augmented tools, and start contributing to the **Phase 1 Ontological Charter Evolution**.

---

## 🗺️ Quick Start Path

To make your first contribution, follow these steps:

```
                  [ 1. Select your AI IDE / Tooling Stack ]
                                 │
                                 ▼
                  [ 2. Read .agents/AGENTS.md Guidelines ]
                                 │
                                 ▼
                  [ 3. Consult memory/project-state.md ]
                                 │
                                 ▼
                  [ 4. Fetch tasks from the Active Sprint ]
                                 │
                                 ▼
                  [ 5. DELIBERATE, CRITIQUE & WRITE WIKI ]
```

---

## 🛠️ 1. Selecting Your AI-Augmented Tooling Stack

You do not need paid subscriptions to contribute. You can choose from a variety of mainstream, premium, agentic, or Chinese tech stacks to assist your workflow.

### Premium & Mainstream Stacks
*   **Google Antigravity**: Ideal for deep agentic orchestration, running automated verification scripts, and multi-agent operations.
*   **VS Code + GitHub Copilot / Gemini Code Assist**: The standard baseline stack for inline autocompletion and structural editing.
*   **Claude Code (by Anthropic)**: A terminal-based agent interface that can execute shell commands, edit files directly, and run verification loops. Highly effective for deep context ingestion.
*   **OpenAI Codex / Copilot Engine**: Powers backend code completion and handles complex multi-turn logic in mainstream editors.
*   **Amazon Q Developer (formerly AWS Q / Kiro context)**: AWS's enterprise AI developer tool for code generation, security scanning, and multi-file architecture planning.
*   **Kimi CoWork (by Moonshot AI)**: Highly recommended for collaborative research, extensive documentation synthesis, and processing large-context philosophical texts.

### Standalone AI IDEs (With Free Tiers)
*   **Cursor**: Fork of VS Code with codebase indexing. The free tier gives **50 premium requests/month** (Claude 3.7 Sonnet, GPT-4o). You can plug in your own API keys (from Google AI Studio or OpenAI) if you run out of credits.
*   **Windsurf (by Codeium)**: Features the autonomous "Cascade" agent mode. Highly competitive free tier using Codeium's proprietary optimized models.
*   **Trae AI (by ByteDance)**: Standalone AI IDE with an "Agent" mode that autonomously fixes errors, edits across files, and runs terminal commands. Currently **completely free** (subsidized for market share).
*   **MarsCode (by ByteDance)**: VS Code/JetBrains extension and a browser-based Cloud IDE.

### Bring Your Own Model (BYOM) / Free Key Route
*   **Cline (Formerly Claude Dev)**: Open-source autonomous agent extension for VS Code. Connect it to **Google AI Studio (Gemini Flash free tier keys)** or **OpenRouter** to run agentic actions at zero cost.
*   **Continue.dev**: Open-source Copilot alternative. Connect it to **Ollama** to run models like `DeepSeek-Coder` or `Llama-3` locally on your machine for 100% free, private, unlimited assistance.

---

## 🧑‍🤝‍🧑 2. Understanding Your Human Role

Check [`docs/governance/ROLES.md`](file:///d:/project-global-symbiosis/docs/governance/ROLES.md) to understand the requirements of each role. Currently, the Human roles are:

*   **Project Steward** (Assigned to: **Project Steward role / Human Initiator**): Oversees gates, manages releases, runs retrospective closeouts, and handles git tag promotions.
*   **Domain Expert / Deliberation Circle Member**: Provides async depositions, evaluates tensions, participates in sortition panels, and casts Quadratic Votes (QV).
*   **Community Commenter**: Proposes wording adjustments, raises issues, and reviews pull requests.

---

## 🌀 3. The Active Sprint Loop Tasks

Every iteration is run as an Agile **Sprint** (see [`LOOP.md`](file:///d:/project-global-symbiosis/LOOP.md)). When you participate in a sprint checkpoint, your tasks are:

| Checkpoint | Human Task |
|------------|------------|
| **Sprint Planning** | Project Steward defines the Sprint Goal (e.g. resolving a specific tension) and allocates model roles. |
| **Step 1: Critique Wave** | Human Initiator launches model sessions; Domain Experts check metadata formatting. |
| **Step 2: Synthesis** | Project Steward reviews the synthesis draft and signs off on Gate 1. |
| **Step 3: Arbitration** | Domain Experts record depositions on the tension and cast simulated Quadratic Votes. |
| **Step 4: Draft Proposal** | Project Steward reviews the draft markdown diffs. |
| **Step 5: Validation** | Project Steward verifies validation logs and red-team checks. |
| **Step 6: Lock & Tag** | Project Steward applies git release tags. |
| **Sprint Retrospective** | Steward, Initiator, and Experts review pipeline performance and log anti-patterns to `memory/failure-registry.md`. |

---

## 🧠 4. Grounding Your Context Before Writing

Before you write critiques, proposals, or wiki pages:
1.  Read the **Episodic State Snapshot** ([`memory/project-state.md`](file:///d:/project-global-symbiosis/memory/project-state.md)) to see current goals, active sprint tasks, and open tensions.
2.  Consult the **Decision Registry** ([`memory/decision-registry.md`](file:///d:/project-global-symbiosis/memory/decision-registry.md)) to ensure you are not re-debating settled architectural questions.
3.  Consult the **Failure Registry** ([`memory/failure-registry.md`](file:///d:/project-global-symbiosis/memory/failure-registry.md)) to avoid known critique or wiki anti-patterns (such as shallow universalism or false harmonization).
4.  Browse the **Knowledge Wiki** ([`wiki/README.md`](file:///d:/project-global-symbiosis/wiki/README.md)) to align with the shared vocabulary of Indic, African, East Asian, and systemic traditions.

---

## 🤝 5. Commit & PR Contribution Standards

*   **Branch Naming**: `critique/[sprint-number]-[model-or-expert]-[focus]`
*   **PR Targets**: All PRs must target `main` and tag the Project Steward for review. Direct pushes to `main` are strictly prohibited.
*   **Wiki Requirement**: Every PR that contains a critique must also create or expand at least one wiki article in `wiki/` (under `traditions/` or `concepts/`), and update `wiki/glossary.md` if new terms were introduced.
