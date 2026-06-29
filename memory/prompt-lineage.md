# 📜 Prompt Lineage & Evolution Log
## Memory Type: Procedural — Evolution of active_prompt
## Purpose: Trace why instructions changed over time

---

## v1.0 — Initial Critique Prompt
*   **Focus**: Baseline critique.
*   **Context**: Original prompt deployed to test model feedback on initial charter draft.
*   **Key Finding**: Generated highly generic "helpful" feedback that did not probe structural tensions. Models defaulted to Western rationalist agreement.

---

## v2.0 — Multi-Epistemic & 8-Section Structure
*   **Focus**: Adversarial deconstruction.
*   **Context**: Deployed to force models to adopt specific civilizational lenses (Vedic, Ubuntu, Tianxia, Indigenous). Established the 8-section output structure.
*   **Key Finding**: Dramatically improved critique depth. However, aggregating results remained difficult due to non-standardized layout variations between models.

---

## v2.1 — YAML Metadata & Swadhyay Pravachana (Current)
*   **Focus**: Machine-readability + Knowledge commons contribution.
*   **Context**: Modified to support the Mode 1 IDE execution loop.
*   **Changes Added**:
    1.  **YAML metadata block**: Added at the top of the prompt output so the orchestrator script can automatically validate structure and parse epistemic weights.
    2.  **Section 9 (Swadhyay Pravachana)**: Mandated that all critique runs must create or expand articles in the shared wiki commons (`wiki/`).
    3.  **Indic Traditions disambiguated**: Explicitly listed Jainism, Buddhism, and sikhism as first-class profiles to prevent collapse into generic "Indian philosophy."

---

## Template for Future Versions

```markdown
## v[X.Y] — [Focus Title]
*   **Focus**: [Core target]
*   **Context**: [Why it was created]
*   **Changes Added**:
    1. [Change 1]
    2. [Change 2]
*   **Key Finding**: [What we learned from this prompt version]
```
