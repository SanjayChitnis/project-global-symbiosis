import os
import datetime

def read_file_safe(path):
    if not os.path.exists(path):
        return f"[Error: File {path} not found]"
    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read()

def main():
    print("Building simplified conversational prompt for external AI Chatbots...")
    
    charter_text = read_file_safe("docs/charter_evolution/POLYCENTRIC_CHARTER_v1.0.md")
    
    bundle_content = f"""You are an expert civilizational architect and AI alignment theorist. 

Please review and critique the following "Polycentric Charter of Intent" from at least 3 distinct, even contradictory, cultural and philosophical perspectives (e.g., Indigenous Cosmologies, Western Systems Science, Ubuntu, Cybernetics, Decolonial Critique). 

Your task is to identify semantic vulnerabilities, power enforcement gaps, and temporal scale collapses in this document. Do not harmonize the tensions—let the different epistemic lenses debate the axioms.

Here is the Polycentric Charter:
=============================================
{charter_text}
=============================================

OUTPUT FORMAT REQUIRED:
Please provide your response EXACTLY in the following markdown format so it can be parsed by our orchestrator:

```markdown
---
run_metadata:
  model_id: "YOUR_MODEL_NAME_AND_VERSION"
  timestamp: "{datetime.datetime.now().isoformat()}Z"
  prompt_version: "v2.2"
  baseline_version: "v1.0-polycentric"
  profiles_invoked:
    - name: "Profile Name 1"
      approximate_weight_pct: 40
    - name: "Profile Name 2"
      approximate_weight_pct: 30
    - name: "Profile Name 3"
      approximate_weight_pct: 30
  blocking_tensions_flagged:
    - "TENS-1"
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
*(Draft a new wiki article supporting one of your profiles)*
```
"""

    output_path = "external_sprint_prompt.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(bundle_content)
    
    print(f"Success! Simplified conversational prompt written to: {output_path}")

if __name__ == "__main__":
    main()
