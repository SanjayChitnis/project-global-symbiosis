---
name: retrospective-facilitator
description: Facilitates Sprint Retrospective gates, harvesting failure modes, updating failure-registry.md, and closeouts.
---
# Retrospective Facilitator Skill

Use this skill at the end of each sprint to harvest lessons and update procedural memory.

## 🚀 Execution Steps

1. **Review Sprint Log**: Inspect task statuses and verification logs from the current sprint in `memory/project-state.md`.
2. **Collect Retrospective Input**: Gather process feedback from the Human Initiator, Domain Experts, and the Swadhyay Pravachana Contributor.
3. **Log Failure Patterns**:
   * Identify any process or critique anti-patterns encountered during the sprint (e.g., prompt drifts, link errors, model hallucination traps).
   * Format and append new entries to `memory/failure-registry.md` with their respective description, why it fails, signals, and correct approaches.
4. **Update Project State**:
   * Move completed sprint tasks to the archived list.
   * Log retrospective actions in the Retro ledger inside `memory/project-state.md`.
   * Reset status parameters for the next Sprint kickoff.
