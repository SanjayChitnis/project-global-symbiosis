---
name: critique-synthesis-aggregator
description: Aggregates model critiques, extracts YAML metadata, validates structural compliance, and builds the synthesis report.
---
# Critique Synthesis Aggregator Skill

Use this skill to compile wave critiques into a consolidated synthesis report.

## 🚀 Execution Steps

1. **Scan Critiques**: Scan the `docs/charter_evolution/critiques/` folder to locate critiques belonging to the current wave.
2. **Structural Validation**: Verify that each critique contains:
   * A valid YAML `run_metadata` block at the top.
   * All 8 required section headers (from NIST AI 100-2).
3. **Epistemic Balance Audit**:
   * Run `python scripts/agentic_orchestrator.py balance` to compute profile weights.
   * Highlight under-represented profiles in the balance sheet.
4. **Aggregate Findings**:
   * Run `python scripts/agentic_orchestrator.py synthesize --wave [WAVE_NUMBER]`.
   * Open `docs/charter_evolution/SYNTHESIS_WAVE_[N].md` to verify the generated convergences, tensions, and Polis-style bridging candidates.
5. **Log to project-state.md**: Update next milestone target and status flags.
