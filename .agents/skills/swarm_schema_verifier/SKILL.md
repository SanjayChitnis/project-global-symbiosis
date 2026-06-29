---
name: swarm-schema-verifier
description: Validates critique formatting, structure checks, YAML syntax compliance, and checks for broken wikilinks.
---
# Swarm & Schema Verifier Skill

Use this skill in Step 5.5 to run validation before locking canonical releases.

## 🚀 Execution Steps

1. **Verify Balance Sheet**: Run `python scripts/agentic_orchestrator.py balance` and verify that the output distribution meets target balance parameters.
2. **YAML Compliance**: Confirm that all critiques in the wave contain valid YAML headers at their start.
3. **8-Section Check**: Run the orchestrator's verification commands to check if all necessary section headers are present.
4. **Wiki Link Integrity**: 
   * Scan files in the `wiki/` directory.
   * Verify that all links match the relative format and resolve to existing documents (no absolute system paths, no missing destinations).
5. **Retrospective Setup**: Log verification results to the active sprint backlog inside `memory/project-state.md`.
