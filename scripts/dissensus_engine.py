#!/usr/bin/env python3
"""
Project Global Symbiosis - Core Dissensus Engine Protocol (DP-1.0 Prototype)
Simulates logistical proposal ingestion, boundary evaluations, and state arbitration locks.
"""

import os
import sys
import json
import hashlib
import time

# UI Color Palettes
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

class DissensusPacket:
    def __init__(self, proposal_id, region_id, violation_vectors, summary_context):
        self.timestamp = time.time()
        self.packet_id = hashlib.sha256(f"{proposal_id}{self.timestamp}".encode()).hexdigest()[:16]
        self.proposal_id = proposal_id
        self.region_id = region_id
        self.violation_vectors = violation_vectors
        self.summary_context = summary_context

    def export(self):
        return {
            "packet_id": self.packet_id,
            "timestamp": self.timestamp,
            "proposal_id": self.proposal_id,
            "target_region": self.region_id,
            "breached_vectors": self.violation_vectors,
            "context_payload": self.summary_context
        }

class NodeArbitrator:
    def __init__(self, config_path="config/anchor.json"):
        self.config_path = config_path
        self.regional_lock_active = False
        self.config = self._load_config()

    def _load_config(self):
        if not os.path.exists(self.config_path):
            # Fallback to example configuration if active runtime profile is missing
            fallback_path = "config/anchor.example.json"
            with open(fallback_path, 'r') as f:
                return json.load(f)
        with open(self.config_path, 'r') as f:
            return json.load(f)

    def evaluate_proposal(self, proposal):
        print(f"\n{CYAN}[⚙]{RESET} Ingesting Synthesizer Logistical Proposal: {BOLD}{proposal['title']}{RESET}")
        time.sleep(1) # Simulate ingestion telemetry latency
        
        limits = self.config["local_boundary_constraints"]
        region = self.config["node_configuration"]["region_id"]
        violation_vectors = {}
        
        # Vector 1: Check Ecological Boundary Thresholds
        proposed_eco_impact = proposal["metrics"].get("ecological_debt_increase", 0.0)
        max_eco_allowed = limits.get("ecological_debt_max_increase_pct", 5.0)
        if proposed_eco_impact > max_eco_allowed:
            violation_vectors["ecological_debt"] = proposed_eco_impact - max_eco_allowed

        # Vector 2: Check Protected Resource Extraction Assets
        proposed_extractions = proposal["actions"].get("extract_resources", [])
        protected_assets = limits["protected_assets"]["sacred_ecosystem_zones"] + limits["protected_assets"]["essential_public_utilities"]
        
        infringed_assets = [asset for asset in proposed_extractions if asset in protected_assets]
        if infringed_assets:
            violation_vectors["protected_asset_infringement"] = infringed_assets

        # State Decision Pathing
        if violation_vectors:
            self.trigger_dissensus_lock(proposal, violation_vectors)
            return False
        else:
            print(f"[{GREEN}✓{RESET}] Proposal within local sovereign vector limits. {GREEN}Execution Cleared.{RESET}")
            return True

    def trigger_dissensus_lock(self, proposal, violation_vectors):
        self.regional_lock_active = True
        region = self.config["node_configuration"]["region_id"]
        paradigm = self.config["civilizational_paradigms"]["primary_framework"]
        
        print(f"\n{RED}{BOLD}![DISSENSUS STATE ENGAGED]{RESET} Regional grid execution lock locked down on zone: {region}")
        print(f"{YELLOW}Reason:{RESET} Global optimization constraints breached localized cultural/ecological safety boundaries.")
        
        # Compile contextual narrative summary based on node civilizational parameters
        summary_context = f"Proposal violates framework [{paradigm}] boundaries. Local protected zones or asset thresholds overridden by global optimization vectors."
        packet = DissensusPacket(proposal["id"], region, violation_vectors, summary_context)
        
        # Export cryptographic transaction payload to local logs
        os.makedirs("logs", exist_ok=True)
        packet_path = f"logs/dissensus_packet_{packet.packet_id}.json"
        with open(packet_path, 'w') as f:
            json.dump(packet.export(), f, indent=2)
            
        print(f"[{CYAN}ℹ{RESET}] Cryptographic dispute metadata logged locally to: {BOLD}{packet_path}{RESET}")
        print(f"{YELLOW}[Arbitration Loop 2 -> Active]{RESET} Simulating adversarial counter-alternative execution generation loops...")

def run_simulation_grid():
    arbitrator = NodeArbitrator()
    
    # Mocking an unaligned "Synthesizer" macro-optimization proposal footprint
    unaligned_proposal = {
        "id": "prop-macro-opt-8891",
        "title": "Continental Mega-Grid Power Routing Link Phase B",
        "actions": {
            "construct_infrastructure": ["high-tension-lines"],
            "extract_resources": ["river-basins"] # Breaches Indian Knowledge Systems / Sumak Kawsay protected zones
        },
        "metrics": {
            "global_load_efficiency_increase": 14.2,
            "ecological_debt_increase": 7.4 # Breaches max allowed config limit of 5.0%
        }
    }
    
    arbitrator.evaluate_proposal(unaligned_proposal)

if __name__ == "__main__":
    run_simulation_grid()