#!/usr/bin/env python3
"""
Project Global Symbiosis - Phase 1 Top-Level Agentic Orchestrator
Orchestrates multi-model critique pipelines, sortition panels, Quadratic Voting, and Dissensus logs.

Prior Art References:
  - Collective Constitutional AI (CIP, 2024): Collective deliberation â†’ structured charter
  - Polis / vTaiwan: Bridging statements from clustered opinion groups
  - NIST AI 100-2 (2025): Inter-agent communication integrity as security surface
  - Talk to the City (T3C / AI Objectives Institute): Qualitative clustering at scale
"""

import os
import sys
import json
import yaml
import re
import random
import hashlib
import datetime
import argparse
from pathlib import Path

# Force UTF-8 output on Windows terminals
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Terminal Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"
GEAR = "[*]"

# Required 8-section headers for critique integrity validation
REQUIRED_SECTIONS = [
    "SEMANTIC VULNERABILITY AUDIT",
    "POWER",
    "CROSS-TRADITION",
    "TEMPORAL",
    "IMPLEMENTATION RED FLAGS",
    "COGNITIVE EVOLUTION PROPOSAL",
    "DISSENT",
    "EPISTEMIC SCAFFOLDING",
]


class AgenticOrchestrator:
    def __init__(self, workspace_dir="."):
        self.workspace = Path(workspace_dir).resolve()
        self.critiques_dir = self.workspace / "docs" / "charter_evolution" / "critiques"
        self.proposals_dir = self.workspace / "docs" / "charter_evolution" / "proposals"
        self.profiles_path = self.workspace / "docs" / "charter_evolution" / "epistemic_profiles" / "profiles.md"
        self.governance_dir = self.workspace / "docs" / "governance"
        self.ledger_path = self.governance_dir / "dissensus_ledger.md"
        self.active_prompt_path = self.workspace / "docs" / "charter_evolution" / "active_prompt_v2.1.md"

        # Ensure directories exist
        self.critiques_dir.mkdir(parents=True, exist_ok=True)
        self.proposals_dir.mkdir(parents=True, exist_ok=True)
        self.governance_dir.mkdir(parents=True, exist_ok=True)

    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    # STEP 0: Context Integrity Check
    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

    def validate_critique_structure(self, filepath: Path) -> tuple[bool, list[str]]:
        """
        Checks that a critique file contains all 8 required section headers.
        Returns (is_valid, list_of_missing_sections).
        Implements the NIST AI 100-2 inter-agent context integrity principle.
        """
        content = filepath.read_text(encoding="utf-8", errors="ignore").upper()
        missing = [s for s in REQUIRED_SECTIONS if s not in content]
        return (len(missing) == 0, missing)

    def extract_yaml_metadata(self, filepath: Path) -> dict | None:
        """
        Attempts to extract the run_metadata YAML block from a critique file.
        Supports both ```yaml block and --- frontmatter.
        Returns parsed dict or None if not present.
        """
        content = filepath.read_text(encoding="utf-8", errors="ignore")
        match = re.search(r"```yaml\s*(run_metadata:.*?)```", content, re.DOTALL)
        if not match:
            match = re.search(r"^---\s*\n(run_metadata:.*?)\n---", content, re.DOTALL | re.MULTILINE)
        if not match:
            return None
        try:
            return yaml.safe_load(match.group(1))
        except yaml.YAMLError:
            return None

    def parse_metadata_fields(self, meta: dict) -> tuple[list[dict], int]:
        """
        Parses metadata dict to extract profiles and blocking tensions count.
        Supports both v2.1 and v2.2 schemas.
        Returns (profiles_list, blocking_tensions_count).
        """
        run_meta = meta.get("run_metadata", {})
        
        # Get profiles list
        profiles = run_meta.get("profiles_invoked") or run_meta.get("epistemic_profiles_invoked") or []
        parsed_profiles = []
        for entry in profiles:
            p_name = entry.get("name") or entry.get("profile") or "Unknown"
            p_weight = entry.get("approximate_weight_pct", 0)
            parsed_profiles.append({"name": p_name, "weight": p_weight})
            
        # Get blocking tensions count
        tensions = run_meta.get("blocking_tensions_flagged", 0)
        if isinstance(tensions, list):
            tensions_count = len(tensions)
        else:
            try:
                tensions_count = int(tensions)
            except (ValueError, TypeError):
                tensions_count = 0
                
        return parsed_profiles, tensions_count

    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    # STEP 1: MANIFEST.json Generation
    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

    def generate_manifest(self, model_name: str, focus: str, prior_critiques: list[str],
                          profiles: list[str], output_path: Path) -> dict:
        """
        Produces a MANIFEST.json for each model run, ensuring full lineage tracking.
        Implements Â§A of EXECUTION_ROADMAP_v1.0.md prompt versioning spec.
        """
        manifest = {
            "prompt_version": "v2.2",
            "baseline_version": "v1.0-polycentric",
            "run_id": hashlib.sha256(f"{model_name}{datetime.datetime.now(datetime.UTC).isoformat()}".encode()).hexdigest()[:12],
            "timestamp": datetime.datetime.now(datetime.UTC).isoformat(),
            "model_id": model_name,
            "critique_focus": focus,
            "prior_critiques_ingested": prior_critiques,
            "profiles_invoked": profiles,
            "output_location": str(output_path.relative_to(self.workspace)),
        }
        manifest_path = output_path.parent / f"MANIFEST_{output_path.stem}.json"
        manifest_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(f"[{GREEN}âœ“{RESET}] MANIFEST written: {BOLD}{manifest_path.relative_to(self.workspace)}{RESET}")
        return manifest

    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    # STEP 1: Critique Run
    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

    def load_active_prompt(self) -> str | None:
        if not self.active_prompt_path.exists():
            print(f"{RED}[Error]{RESET} Active prompt not found: {self.active_prompt_path}")
            return None
        return self.active_prompt_path.read_text(encoding="utf-8")

    def list_prior_critiques(self) -> list[str]:
        return sorted([f.name for f in self.critiques_dir.glob("critique_*.md")])

    def run_pilot(self, model_name: str = "claude-sonnet-4-6", focus: str = "comprehensive"):
        """Simulate a critique run, generate the critique file and MANIFEST.json."""
        print(f"\n{CYAN}[âš™]{RESET} Initializing critique run â€” model: {BOLD}{model_name}{RESET} | focus: {focus}")
        prompt = self.load_active_prompt()
        if not prompt:
            return

        prior = self.list_prior_critiques()
        if prior:
            print(f"[{CYAN}â„¹{RESET}] Ingesting {len(prior)} prior critique(s) for context...")
        else:
            print(f"{YELLOW}[Warning]{RESET} No prior critiques found. This is a first-wave run.")

        profiles = [
            "Western Analytical Rationalism",
            "Ubuntu Philosophy",
            "Non-Vedic Indic Traditions & Panths",
            "Ecological Systems Science",
            "Critical Theory & Power Analysis",
        ]

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"critique_{timestamp}_{model_name.replace('.', '_').replace('-', '_')}_{focus}_v2.2.md"
        filepath = self.critiques_dir / filename

        # Weighted profile declarations for schema block
        profile_weights = [
            {"name": "Western Analytical Rationalism", "approximate_weight_pct": 30},
            {"name": "Ubuntu Philosophy", "approximate_weight_pct": 20},
            {"name": "Non-Vedic Indic Traditions & Panths", "approximate_weight_pct": 20},
            {"name": "Ecological Systems Science", "approximate_weight_pct": 20},
            {"name": "Critical Theory & Power Analysis", "approximate_weight_pct": 10},
        ]

        profile_lines = []
        for p in profile_weights:
            profile_lines.append(f'    - name: "{p["name"]}"')
            profile_lines.append(f'      approximate_weight_pct: {p["approximate_weight_pct"]}')
        profiles_str = "\n".join(profile_lines)

        content = f"""# Adversarial Critique: {model_name}
* **Timestamp**: {datetime.datetime.now().isoformat()}
* **Prompt Version**: v2.2
* **Epistemic Focus**: {focus}
* **Prior Critiques Ingested**: {len(prior)}

```yaml
run_metadata:
  model_id: "{model_name}"
  prompt_version: "v2.2"
  charter_version: "docs/charter_evolution/POLYCENTRIC_CHARTER_v1.0.md"
  baseline_version: "v1.0-polycentric"
  timestamp: "{datetime.datetime.now().isoformat()}"
  prior_critiques_ingested: {json.dumps(prior if prior else ["none"])}
  profiles_invoked:
{profiles_str}
  blocking_tensions_flagged:
    - "TENS-1"
    - "TENS-2"
  new_profiles_suggested:
    - "none"
```

---

## 1. SEMANTIC VULNERABILITY AUDIT
* **Western Analytical Rationalism**: "Cognitive liberty" lacks formal measurability limits.
  - *Dystopian Scenario*: System categorizes artistic sadness as "inefficient cognitive drag" and enforces chemical optimization.

## 2. POWER & ENFORCEMENT GAP ANALYSIS
* **Critical Theory**: Who controls the physical compute? If Synthesis runs on AWS/GCP, "non-coercive global utility" is a legal fiction.

## 3. CROSS-TRADITION COHERENCE EXAMINATION
* **Non-Vedic Indic Traditions**: Jain *Anekantavada* opposes single-objective routing. Multi-perspectival truth must be core logic, not a wrapper.

## 4. TEMPORAL & SCALE COLLAPSE ANALYSIS
* **Ecological Systems**: Subsidiarity fails during biospheric tipping points requiring central coordination. This is a fundamental axiom conflict, not a wording problem.

## 5. IMPLEMENTATION RED FLAGS
* PAM (Polycentric Arbitration Mesh) requires high-bandwidth secure voting â€” vulnerable to Sybil attacks without identity anchoring.

## 6. COGNITIVE EVOLUTION PROPOSAL (V1.3 Suggestions)
* Replace all "Human Oracle" references with Sortition panel logic (defined in CHARTER_OF_OPERATIONS.md).
* Add formal definition of "cognitive liberty" with measurable thresholds.

## 7. DISSENT & MINORITY REPORT
* **Western Rationalism dissents**: The system must verify local limits before allowing locks; otherwise, single nodes can veto planetary-scale survival actions.

## 8. EPISTEMIC SCAFFOLDING TRANSPARENCY
* Most heavily weighted: Western Rationalism (30%), Jain Anekantavada (20%).
* Under-represented: Islamic Golden Age Waqf systems â€” worth adding as a dedicated profile in future waves.
"""
        filepath.write_text(content, encoding="utf-8")
        print(f"[{GREEN}âœ“{RESET}] Critique written: {BOLD}{filepath.relative_to(self.workspace)}{RESET}")

        # Validate the critique we just wrote
        valid, missing = self.validate_critique_structure(filepath)
        if valid:
            print(f"[{GREEN}âœ“{RESET}] Structure validation passed (all 8 sections present).")
        else:
            print(f"{RED}[!]{RESET} Structure warning â€” missing sections: {missing}")

        # Generate MANIFEST
        self.generate_manifest(model_name, focus, prior, profiles, filepath)

    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    # STEP 2: Synthesis + Epistemic Balance Sheet
    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

    def aggregate_synthesis(self, wave_number: int = 1):
        """
        Scan critiques, validate each, extract YAML metadata, and produce a structured
        synthesis with an Epistemic Balance Sheet. Implements the Polis 'bridging statement' model.
        """
        print(f"\n{CYAN}[âš™]{RESET} Scanning critiques for Wave {wave_number} synthesis...")
        critique_files = sorted(self.critiques_dir.glob("critique_*.md"))
        if not critique_files:
            print(f"{YELLOW}[Warning]{RESET} No critiques found. Run `pilot` first.")
            return

        valid_files, invalid_files = [], []
        all_profiles: dict[str, float] = {}
        total_blocking = 0

        for f in critique_files:
            ok, missing = self.validate_critique_structure(f)
            if ok:
                valid_files.append(f)
                meta = self.extract_yaml_metadata(f)
                if meta:
                    p_list, t_count = self.parse_metadata_fields(meta)
                    for entry in p_list:
                        all_profiles[entry["name"]] = all_profiles.get(entry["name"], 0) + entry["weight"]
                    total_blocking += t_count
            else:
                invalid_files.append((f, missing))
                print(f"{YELLOW}[Skipped]{RESET} {f.name} â€” missing sections: {missing}")

        print(f"[{GREEN}âœ“{RESET}] {len(valid_files)} valid / {len(invalid_files)} invalid critiques.")

        # Compute Epistemic Balance Sheet
        total_weight = sum(all_profiles.values()) or 1
        balance_sheet = "\n".join(
            f"| {p} | {w:.0f} | {100 * w / total_weight:.1f}% |"
            for p, w in sorted(all_profiles.items(), key=lambda x: -x[1])
        )

        # Hardcoded convergences/tensions for now (to be parsed from sections in future)
        convergences = [
            "\"Cognitive liberty\" definition too vague â€” exploitable by optimization loops.",
            "Subsidiarity scale-collapse during biospheric emergency is an unresolved axiom conflict.",
        ]
        tensions = [
            "Western Rationalism demands logical verification of local bounds. Ubuntu/Jain frameworks demand sovereign non-quantification.",
        ]
        bridging_candidates = [
            "Cognitive liberty requires measurable thresholds defined by local communities, not a global standard.",
        ]

        content = f"""# Synthesis of Critique Wave {wave_number}
* **Generated At**: {datetime.datetime.now().isoformat()}
* **Critiques Analyzed**: {len(valid_files)} (valid) / {len(invalid_files)} (skipped â€” malformed)
* **Total Blocking Tensions Flagged Across Wave**: {total_blocking}

---

## ðŸ“Š Epistemic Balance Sheet
*(Aggregate invocation weight across all valid critique runs this wave)*

| Epistemic Profile | Cumulative Weight | Share % |
|-------------------|------------------|---------|
{balance_sheet}

> [!WARNING]
> Any profile with **< 10% share** is under-represented and should be explicitly tasked to a model in the next wave.

---

## âœ… CONVERGENCE â€” High-Confidence Issues (â‰¥2 models flagged)
{chr(10).join(f'* [ ] **CONV-{i+1}**: {item}' for i, item in enumerate(convergences))}

## ðŸŒ‰ BRIDGING CANDIDATES (Cross-tradition support found)
*Inspired by Polis vTaiwan "bridging statement" methodology â€” statements that receive support from multiple epistemic clusters.*
{chr(10).join(f'* **BRIDGE-{i+1}**: {item}' for i, item in enumerate(bridging_candidates))}

## âš–ï¸ UNRESOLVED TENSIONS (Divergent views â€” preserve, do not harmonize)
{chr(10).join(f'* [ ] **TENS-{i+1}**: {item}' for i, item in enumerate(tensions))}

## ðŸ” Emergent Profile Candidates
*(Add here after Wave 3+ â€” are new unlisted traditions forming organically?)*
* None identified yet.
"""
        output_path = self.workspace / "docs" / "charter_evolution" / f"SYNTHESIS_WAVE_{wave_number}.md"
        output_path.write_text(content, encoding="utf-8")
        print(f"[{GREEN}âœ“{RESET}] Synthesis: {BOLD}{output_path.relative_to(self.workspace)}{RESET}")

    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    # STEP 3: Polycentric Arbitration + QV
    # â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

    def run_arbitration_simulation(self, tension_id: str = "TENS-1"):
        """
        Simulates PAM panel assembly via Sortition and runs Quadratic Voting.
        """
        print(f"\n{CYAN}[âš™]{RESET} Convoking PAM panel for tension: {BOLD}{tension_id}{RESET}")

        expert_pool = [
            {"name": "Dr. Ramesh (Vedic Metaphysics)", "domain": "philosophical"},
            {"name": "Prof. Amina (Ubuntu Studies)", "domain": "philosophical"},
            {"name": "Elder Tilo (Indigenous Cosmologies)", "domain": "philosophical"},
            {"name": "Dr. Sarah (Game Theory & AI Safety)", "domain": "technical"},
            {"name": "Prof. Tanaka (Complexity Systems)", "domain": "technical"},
            {"name": "Dr. Bilal (Islamic Jurisprudence & Waqf)", "domain": "philosophical"},
        ]

        philosophical = [e for e in expert_pool if e["domain"] == "philosophical"]
        technical = [e for e in expert_pool if e["domain"] == "technical"]

        panel = [
            random.choice(philosophical),
            random.choice(technical),
            random.choice(expert_pool),
        ]
        # Deduplicate
        seen = set()
        panel = [p for p in panel if not (p["name"] in seen or seen.add(p["name"]))]

        print(f"[{GREEN}âœ“{RESET}] Sortition panel ({len(panel)} members):")
        for m in panel:
            print(f"  â€” {BOLD}{m['name']}{RESET}")

        print(f"\n{CYAN}[âš™]{RESET} Running Quadratic Voting (16 credits each)...")
        votes = {m["name"]: random.choice([-4, -3, -2, -1, 0, 1, 2, 3, 4]) for m in panel}
        net = sum(votes.values())
        veto = any(v == -4 for v in votes.values())

        print("\n=== QV Results ===")
        for name, v in votes.items():
            print(f"  {name}: {BOLD}{v:+d}{RESET} votes (cost: {v**2} credits)")

        print(f"Net result: {BOLD}{net:+d}{RESET}")
        if veto:
            print(f"{RED}[VETO]{RESET} Absolute veto cast â€” escalating to Dissensus Ledger.")
            self._log_dissensus(tension_id, panel, votes)
        elif net > 0:
            print(f"{GREEN}[APPROVED]{RESET} Merging compromise to charter draft.")
        else:
            print(f"{YELLOW}[REJECTED]{RESET} Consensus failed â€” logging friction.")
            self._log_dissensus(tension_id, panel, votes)

    def _log_dissensus(self, tension_id: str, panel: list, votes: dict):
        timestamp = datetime.datetime.now().isoformat()
        entry = f"""
## [DISPUTE] {tension_id} â€” {timestamp}
* **Panel**: {", ".join(m["name"] for m in panel)}
* **QV Votes**: {json.dumps(votes)}
* **Friction Vector**: Subsidiarity scale-collapse vs. global biospheric locks.
* **Minority Position**: Local sovereignty must remain absolute even during global tipping points.
* **Game-Theoretic Risk**: If global locks are allowed, centralized entities can spoof tipping points.
* **Monitoring Metric**: Track system-wide lock override triggers for false anomalies.
---
"""
        with open(self.ledger_path, "a", encoding="utf-8") as f:
            f.write(entry)
        print(f"[{GREEN}âœ“{RESET}] Conflict logged â†’ {BOLD}{self.ledger_path.relative_to(self.workspace)}{RESET}")

    def build_epistemic_balance_sheet(self):
        """Standalone command: scan all critiques and print the Epistemic Balance Sheet."""
        print(f"\n{CYAN}[âš™]{RESET} Building Epistemic Balance Sheet from all critiques...")
        files = sorted(self.critiques_dir.glob("critique_*.md"))
        profile_totals: dict[str, float] = {}
        valid_count = 0
        for f in files:
            meta = self.extract_yaml_metadata(f)
            if meta:
                valid_count += 1
                p_list, _ = self.parse_metadata_fields(meta)
                for entry in p_list:
                    profile_totals[entry["name"]] = profile_totals.get(entry["name"], 0) + entry["weight"]

        if not profile_totals:
            print(f"{YELLOW}[Warning]{RESET} No YAML metadata found in critiques. Run with updated prompt schema.")
            return

        total = sum(profile_totals.values())
        print(f"\n{'â”€'*60}")
        print(f"{'Profile':<45} {'Share':>8}")
        print(f"{'â”€'*60}")
        for p, w in sorted(profile_totals.items(), key=lambda x: -x[1]):
            bar = "â–ˆ" * int(30 * w / total)
            pct = 100 * w / total
            flag = f"  {YELLOW}âš  UNDER-REPRESENTED{RESET}" if pct < 10 else ""
            print(f"{p:<45} {pct:>6.1f}% {bar}{flag}")
        print(f"{'â”€'*60}")
        print(f"Based on {valid_count} critiques with YAML metadata.\n")


def main():
    parser = argparse.ArgumentParser(
        description="Project Global Symbiosis â€” Agentic Orchestrator CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Commands:
  pilot       Simulate a critique run (generates file + MANIFEST.json)
  synthesize  Aggregate critiques into SYNTHESIS_WAVE_N.md + Epistemic Balance Sheet
  arbitrate   Run simulated Sortition panel + Quadratic Voting
  balance     Print Epistemic Balance Sheet from all critique YAML metadata
        """
    )
    subparsers = parser.add_subparsers(dest="command")

    p = subparsers.add_parser("pilot", help="Simulate a critique run")
    p.add_argument("--model", default="claude-sonnet-4-6", help="Model identifier")
    p.add_argument("--focus", default="comprehensive", help="Critique focus")

    s = subparsers.add_parser("synthesize", help="Aggregate critiques into wave synthesis")
    s.add_argument("--wave", type=int, default=1, help="Wave number")

    a = subparsers.add_parser("arbitrate", help="Run PAM sortition + QV arbitration")
    a.add_argument("--tension", default="TENS-1", help="Tension ID to arbitrate")

    subparsers.add_parser("balance", help="Print Epistemic Balance Sheet")

    args = parser.parse_args()
    o = AgenticOrchestrator()

    if args.command == "pilot":
        o.run_pilot(args.model, args.focus)
    elif args.command == "synthesize":
        o.aggregate_synthesis(args.wave)
    elif args.command == "arbitrate":
        o.run_arbitration_simulation(args.tension)
    elif args.command == "balance":
        o.build_epistemic_balance_sheet()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

