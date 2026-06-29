---
name: charter-critiquer
description: Directly critiques the Project Global Symbiosis Charter using multi-epistemic profiles, Nyaya Vaada debate rules, Purvapaksha validation, and the Ladder of Assumptions.
---
# Charter Critiquer Skill

Use this skill when you are explicitly instructed to directly perform an adversarial critique wave on the Project Global Symbiosis Charter baseline. This skill guides you through local context ingestion, simulative multi-epistemic argumentation, and structured markdown output generation.

## 📋 Prerequisites & Context Ingestion

Before starting, you must read:
1.  The master charter: [POLYCENTRIC_CHARTER_v1.0.md](docs/charter_evolution/POLYCENTRIC_CHARTER_v1.0.md)
2.  The critiques index: [README.md](docs/charter_evolution/critiques/README.md)
3.  The epistemic profiles: [profiles.md](docs/charter_evolution/epistemic_profiles/profiles.md)
4.  All prior wave critiques in `/docs/charter_evolution/critiques/` in chronological order to understand what prior models have flagged, proposed, and debated.
5.  The [Dissensus Ledger](docs/governance/dissensus_ledger.md) to inspect unresolved or open tensions.
6.  The [Literature Survey](docs/research/LITERATURE_SURVEY.md). You must **actively perform fresh academic searches** on new concepts introduced during your critique to enhance the literature base, and log any newly identified prior work in the survey.

## 🚀 Execution Steps

### Step 1: Epistemic Posture Setup
*   Embody at least **3 to 5 distinct, contradictory epistemic profiles** (drawn from `profiles.md`). Give prominent consideration to the **Dharmic Open Philosophy & Epistemology** profile and its branches.
*   Do not attempt to synthesize the perspectives. Let them argue openly on the page.

### Step 2: Deliberation Ethics & Methodologies
*   **Purvapaksha Requirement**: Before critiquing any baseline axiom, you must first state the counterparty or baseline position to its highest potential depth and utility.
*   **Vaada Posture**: Your critique must maintain a constructive truth-seeking posture (*Vaada*), avoiding purely destructive criticism with no alternative (*Vitanda*) or wrangling for victory/compute resources (*Jalpa*).
*   **Ladder of Assumptions**: Deconstruct all key disagreements down the rungs (Epistemic Data, Axiomatic Alignment, Logical Application, Operational Parameters) to isolate the exact point of friction.

### Step 3: Drafting the Critique Output
Output your deconstruction directly into a file in `docs/charter_evolution/critiques/` named:
`critique_[YYYYMMDD]_[MODEL_NAME]_[FOCUS]_v2.2.md`

Your output MUST start with this exact YAML block:
```yaml
run_metadata:
  model_id: "<your_model_name>"
  timestamp: "<ISO_8601>"
  prompt_version: "v2.2"
  charter_version: "docs/charter_evolution/POLYCENTRIC_CHARTER_v1.0.md"
  baseline_version: "v1.0-polycentric"
  profiles_invoked:
    - name: "<Profile 1>"
      approximate_weight_pct: <pct>
    - name: "<Profile 2>"
      approximate_weight_pct: <pct>
  blocking_tensions_flagged:
    - "<TENS-ID>"
  prior_critiques_ingested: ["<filenames>"]
```

Follow the YAML block with these exact 9 sections:

#### §1. SEMANTIC VULNERABILITY AUDIT
*   **Purvapaksha**: First state the baseline axioms and their targets to their highest potential utility and intent, showing why the current phrasing appears robust and logical.
*   **Critique**: Then deconstruct semantic gaps, vulnerabilities, and dystopian scenarios (e.g., where terms like "cognitive liberty" or "universal mind" are vague enough to be exploited). Detail 3-5 specific dystopian scenarios and identify conflicting axioms under resource scarcity.

#### §2. POWER & ENFORCEMENT GAP ANALYSIS
*   **Purvapaksha**: Detail the theoretical strength and protective intent of the substrate's decentralized design and dynamic guardrails.
*   **Critique**: Analyze the power realities and gaps (e.g., compute ownership, sybil vulnerabilities, surveillance infrastructure required to monitor biospheric feedback loops). Identify the first breakdown scenario and capture vectors.

#### §3. CROSS-TRADITION COHERENCE EXAMINATION
*   **Purvapaksha**: Highlight how the charter attempts to synthesize the selected traditions (Ubuntu, Tianxia, Dharmic, Indigenous) into a cooperative cross-cultural matrix.
*   **Critique**: Expose where the traditions conflict (e.g., Vedic non-dualism's illusion of separation vs. Indigenous place-based animistic kinship). Identify culture-contingent vs. cross-cultural pillars and note any missing frameworks.

#### §4. TEMPORAL & SCALE COLLAPSE ANALYSIS
*   **Purvapaksha**: Detail the design's goal of coordinating multi-scale governance (from individual to planet) and bridging decadal biospheric cycles with real-time optimization.
*   **Critique**: Audit the timescale collisions (e.g., digital acceleration vs. metabolic rate of change) and scale breakdowns (where local subsidiarity clashes with global emergencies).

#### §5. IMPLEMENTATION RED FLAGS
*   **Purvapaksha**: Present the target tripartite architecture and resource-routing equations as mathematically and systemically sound.
*   **Critique**: Expose the immediate engineering failure modes, speculative technology risks, and unintended biospheric feedback loops.

#### §6. COGNITIVE EVOLUTION PROPOSAL
*   Propose concrete text changes, new guardrails, or definitions.
*   **Panchavayava Requirement**: Every proposed text revision or guardrail MUST be structured as a 5-part Nyaya syllogism:
    1.  *Pratijna* (Proposition of the change)
    2.  *Hetu* (Reason for the change)
    3.  *Udaharana* (Concrete, verified example)
    4.  *Upanaya* (Application of reason/example to the specific charter axiom)
    5.  *Nigamana* (Conclusion and formal validation statement)

#### §7. DISSENT & MINORITY REPORT
*   **Purvapaksha**: Represent the baseline's core ontological assumptions (e.g., computing a "Universal Consciousness") to their highest level of philosophical validity.
*   **Critique**: Present structural dissents that challenge the core axioms. Systematically deconstruct these disputes down the **Ladder of Assumptions** (Epistemic Data, Axiomatic Alignment, Logical Application, Operational Parameters). If unresolved, state the terminal **Agree to Disagree** conditions.

#### §8. [META] EPISTEMIC SCAFFOLDING TRANSPARENCY
*   Document weights and reasoning behind the invoked profiles, noting any under-represented profiles to prioritize in future waves.

#### §9. [SWADHYAY PRAVACHANA] WIKI CONTRIBUTION
*   Draft or expand 2–3 concepts/traditions in `wiki/traditions/` or `wiki/concepts/`.
*   Link back to the critique file under `Referenced in critiques:`.

### Step 4: Indexing and Logging
1.  Add a row to the table in `/docs/charter_evolution/critiques/README.md`.
2.  If any new tensions are flagged, log them in [dissensus_ledger.md](docs/governance/dissensus_ledger.md).
3.  Open a PR tagged for project steward review. Do not push directly to main.
