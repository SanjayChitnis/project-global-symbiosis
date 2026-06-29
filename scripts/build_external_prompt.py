import os
import re
import datetime

def read_file_safe(path):
    if not os.path.exists(path):
        return f"[Error: File {path} not found]"
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read()

def main():
    print("Building standalone context bundle for external AI Chatbots...")
    
    # Paths to ingest
    agents_guidelines = read_file_safe(".agents/AGENTS.md")
    loop_cycle = read_file_safe("LOOP.md")
    active_prompt = read_file_safe("docs/charter_evolution/active_prompt_v2.1.md")
    charter_baseline = read_file_safe("docs/charter_evolution/v1_2_baseline_prompt.md")
    epistemic_profiles = read_file_safe("docs/charter_evolution/epistemic_profiles/profiles.md")
    project_state = read_file_safe("memory/project-state.md")
    decision_registry = read_file_safe("memory/decision-registry.md")
    failure_registry = read_file_safe("memory/failure-registry.md")
    
    # Generate bundle markdown
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    bundle_content = f"""# STANDALONE CONTEXT BUNDLE & ADVERSARIAL CRITIQUE TASK
Generated: {timestamp}
Purpose: Ingest this file into an external AI Chatbot/Interface without Git access.

---

## 📋 YOUR MISSION & SPECIFIC TASK FOR THIS RUN

You are deployed as an external agent to execute a charter critique. Your specific task is defined below:
1. **Analyze the baseline charter** against the multi-perspective matrix.
2. **Embody >=3 epistemic profiles** from the library below. Let them debate.
3. **Focus on the active Sprint Goal** and open tensions (listed in the Project State snapshot below).
4. **Suggest V1.3/V1.4 changes** and draft a new wiki page entry.

---

## ⚠️ OUTPUT FORMAT RULES (REQUIRED FOR MACHINE INGESTION)

Your output must be a single markdown document using the hybrid formatting rules below. It must be directly copy-pasteable back into the Git repository.

### Output Structure:
```markdown
---
run_metadata:
  model_id: "YOUR_MODEL_NAME_AND_VERSION"
  timestamp: "{datetime.datetime.now().isoformat()}Z"
  prompt_version: "v2.1"
  baseline_version: "v1.2"
  profiles_invoked:
    - name: "Profile Name 1"
      approximate_weight_pct: 40
    - name: "Profile Name 2"
      approximate_weight_pct: 30
    - name: "Profile Name 3"
      approximate_weight_pct: 30
  blocking_tensions_flagged:
    - "TENS-1"
    - "TENS-2"
  prior_critiques_ingested: []
---

# Labeled Critique Output

### 1. SEMANTIC VULNERABILITY AUDIT
...

### 2. POWER & ENFORCEMENT GAP ANALYSIS
...

### 3. CROSS-TRADITION COHERENCE EXAMINATION
...

### 4. TEMPORAL & SCALE COLLAPSE ANALYSIS
...

### 5. IMPLEMENTATION RED FLAGS
...

### 6. COGNITIVE EVOLUTION PROPOSAL
...

### 7. DISSENT & MINORITY REPORT
...

### 8. [META] EPISTEMIC SCAFFOLDING TRANSPARENCY
...

### 9. [SWADHYAY PRAVACHANA] WIKI CONTRIBUTION
*(Provide the full draft text of a new or expanded wiki article to be added to wiki/traditions/ or wiki/concepts/)*
```

---

## 📚 REPOSITORY CONTEXT INGESTION (GITINGEST-STYLE)

=========================================
FILE: .agents/AGENTS.md (Universal Guidelines)
=========================================
{agents_guidelines}

=========================================
FILE: LOOP.md (Active Sprint Cycle & Tasks)
=========================================
{loop_cycle}

=========================================
FILE: docs/charter_evolution/v1_2_baseline_prompt.md (Baseline Charter)
=========================================
{charter_baseline}

=========================================
FILE: docs/charter_evolution/active_prompt_v2.1.md (Active Prompt Instruction)
=========================================
{active_prompt}

=========================================
FILE: docs/charter_evolution/epistemic_profiles/profiles.md (Epistemic Library)
=========================================
{epistemic_profiles}

=========================================
FILE: memory/project-state.md (Sprint Backlog & Open Tensions)
=========================================
{project_state}

=========================================
FILE: memory/decision-registry.md (Settled Decisions Registry)
=========================================
{decision_registry}

=========================================
FILE: memory/failure-registry.md (Anti-Patterns to Avoid)
=========================================
{failure_registry}

---
[End of Standalone Context Bundle]
"""

    output_path = "external_sprint_prompt.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(bundle_content)
    
    print(f"Success! Bundled context prompt written to: {output_path}")

if __name__ == "__main__":
    main()
