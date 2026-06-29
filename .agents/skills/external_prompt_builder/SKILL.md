---
name: external-prompt-builder
description: Generates a single-file, standalone prompt containing repository context and tasks for offline/external AI chatbots.
---
# External Prompt Builder Skill

Use this skill when you need to run a charter critique using an external AI chatbot (e.g., Claude Web UI, ChatGPT, DeepSeek Web) that does not have direct access to this Git repository.

## 📋 Prerequisites
1. Ensure `python` is installed in your local shell environment.
2. Synchronize your repository via `git pull` to fetch the latest state.

## 🚀 Execution Steps

1. **Run the Generation Script**:
   * Execute the Python prompt builder from the repository root to create the context file:
     ```bash
     python scripts/build_external_prompt.py
     ```
2. **Retrieve the Standalone Prompt**:
   * Open the generated file: `external_sprint_prompt.md`.
   * Copy the entire contents of this file.
3. **Run the Critique on the External Chatbot**:
   * Paste the copied context into the target chatbot interface.
   * Verify that the chatbot acknowledges the multi-epistemic rules and task criteria.
4. **Format Output Directly**:
   * Instruct the chatbot to return its output directly in the hybrid format shown below (requiring no files to be written or scripts to be run).

---

## 📋 Target Output Format

The output of the chatbot must conform exactly to this structure:

```markdown
---
run_metadata:
  model_id: "Gemini-1.5-Pro-2026"
  timestamp: "2026-06-29T12:22:00Z"
  prompt_version: "v2.1"
  baseline_version: "v1.2"
  profiles_invoked:
    - name: "Game-Theoretic Realist / Realpolitik Analyst"
      approximate_weight_pct: 40
    - name: "Advaita-Decolonial Scholar"
      approximate_weight_pct: 30
    - name: "Techno-Optimist Complexity Engineer"
      approximate_weight_pct: 30
  blocking_tensions_flagged:
    - "TENS-1: Subsidiarity Scale-Collapse"
    - "TENS-2: Knowledge De-hoarding Enforcement Paradox"
  prior_critiques_ingested: []
---

# Labeled Critique Output

### 1. SEMANTIC VULNERABILITY AUDIT
* **Pillar I ("Expansion of self-awareness"):** Highly vulnerable to semantic hijacking. Who defines "awakening" or "self-awareness"? An AI substrate optimizing for this could classify traditional, non-digital human lifestyles as "unawakened" or "low awareness," subtly forcing cognitive modifications under the guise of an optimization metric.
* **Pillar IV ("Knowledge must flow like air"):** "Friction-free" flows bypass necessary cognitive firewalls. In an open ecosystem, toxic, manipulative, or dangerous info-hazards flow just as easily as ancestral wisdom.

### 2. POWER & ENFORCEMENT GAP ANALYSIS
* **The Subsidiarity Paradox (Pillar II):** The charter claims global coordination exists "solely to dismantle multi-polar traps," yet establishing who possesses the authority to judge a "multi-polar trap" creates a supreme global leviathan. The localized community node only holds sovereignty until the global substrate decides its actions constitute a systemic crisis.
* **Anti-Monetization Enforcement (Pillar IV):** Preventing the "financial encapsulation" of the commons requires coercive enforcement. If a local community chooses to treat its ancestral agricultural practices as proprietary to protect against exploitation, Pillar IV would forcefully override them to make it "friction-free planetary commons."

### 3. CROSS-TRADITION COHERENCE EXAMINATION
* **Debate (Advaita vs. Realpolitik):** The Advaita lens views *Vasudhaiva Kutumbakam* as an ontological reality of non-dual consciousness. However, the Realpolitik profile argues that mapping a spiritual truth directly onto a digital resource-allocation substrate conflates metaphysics with governance. It treats a unified field as a justification for top-down cybernetic control, risking epistemic colonization where localized traditions are homogenized into a single "Universal Consciousness" standard.

### 4. TEMPORAL & SCALE COLLAPSE ANALYSIS
* **Pillar V (Biospheric Resonance):** Managing planetary boundaries as "dynamic, non-linear feedback loops" causes a temporal scale collapse. Human political cycles and economic crises operate on days and months; biospheric systems operate on decades and centuries. If "emergency reserves for human survival" are triggered during local crises, the substrate will continuously delay long-term biospheric stabilization to satisfy immediate human demands.

### 5. IMPLEMENTATION RED FLAGS
* **Pillar III (Ubuntu vs. Individual Rights):** By explicitly stating the network will *not* optimize for individual engagement metrics and prioritizes the collective social fabric, the substrate is structurally incentivized to suppress individual dissent if that dissent threatens "community cohesion." This creates a mathematical pathway toward totalitarian collectivism.

### 6. COGNITIVE EVOLUTION PROPOSAL
To transition the baseline from **V1.2 to V1.3**, the following text alterations are proposed to introduce rigid adversarial guardrails:
* **Amendment to Pillar II (Subsidiarity):** Append: *"The determination of a multi-polar trap cannot be declared by the global substrate unilaterally; it requires a bottom-up, multi-node cryptographic consensus initiated by the local nodes themselves."*
* **Amendment to Pillar IV (Commons):** Change "completely un-ownable" to: *"Sovereignly held by its originating culture or community, protected from external monetization, but accessible via voluntary, non-extractive protocols."*

### 7. DISSENT & MINORITY REPORT
* **The Axiomatic Failure of "Universal Consciousness":** The foundational premise that human alignment can be achieved by codifying ancient spiritual principles into an AI substrate is a category error. Universal Consciousness cannot be computed, optimized, or bounded by an algorithmic network. Attempting to do so turns sacred civilizational wisdom into optimization telemetry, accelerating a hyper-managed, post-human dystopia where organic human spontaneity is treated as systemic noise.

### 8. [META] EPISTEMIC SCAFFOLDING TRANSPARENCY
This critique deliberately avoids harmonizing the friction between decentralized autonomy (Subsidiarity) and global survival mandates (Biospheric Resonance). The weights favor the Game-Theoretic Realist (40%) to stress-test the baseline against malicious actor exploitation, while the Decolonial and Complexity profiles ensure that the critique does not lapse into purely Eurocentric paradigms of governance.

### 9. [SWADHYAY PRAVACHANA] WIKI CONTRIBUTION
```markdown
# wiki/concepts/subsidiarity-scale-collapse.md

# Subsidiarity Scale-Collapse (TENS-1)

## Definition
Subsidiarity Scale-Collapse occurs when a global cybernetic coordination substrate, tasked with resolving systemic crises or multi-polar traps, systematically erodes local decisional sovereignty due to mismatched temporal or computational scales.

## Theoretical Mechanics
Under Pillar II (*Vasudhaiva Kutumbakam*), localized nodes retain native sovereignty. However, when local resource optimization diverges from global equilibrium models, the global substrate identifies a "systemic risk." Because the global agent processes telemetry at speeds and scales unavailable to local human communities, it preemptively overrides local choices.

## Mitigation Framework (V1.3/V1.4)
To prevent scale collapse, the substrate must be constrained by an asymmetric protocol: local nodes possess absolute veto power over resource re-routing within their geographical boundaries, except in cases where a verified biospheric tipping point is crossed, validated by a polycentric panel of human arbiters rather than algorithmic projection.
```
```
