#!/usr/bin/env python3
"""
Project Global Symbiosis - Core Dissensus Engine Protocol (DP-1.1)
Simulates logistical proposal ingestion, boundary evaluations, state arbitration locks,
and deliberative posture checks (Nyaya Vaada rules, Ladder of Assumptions, Agree to Disagree).
"""

import os
import sys
import json
import hashlib
import time
from typing import Dict, Any, List, Optional

# UI Color Palettes
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

class DissensusPacket:
    def __init__(self, proposal_id: str, region_id: str, dissenting_nodes: List[str], violation_vectors: Dict[str, Any], context: str):
        self.timestamp = time.time()
        self.packet_id = hashlib.sha256(f"{proposal_id}{self.timestamp}".encode()).hexdigest()[:16]
        self.proposal_id = proposal_id
        self.region_id = region_id
        self.dissenting_nodes = dissenting_nodes
        self.violation_vectors = violation_vectors
        self.context_payload = context  # Structured using Purvapaksha & Panchavayava
        self.timestamp = time.time()

    def export(self) -> Dict[str, Any]:
        return {
            "packet_id": self.packet_id,
            "timestamp": self.timestamp,
            "proposal_id": self.proposal_id,
            "target_region": self.region_id,
            "dissenting_nodes": self.dissenting_nodes,
            "breached_vectors": self.violation_vectors,
            "context_payload": self.context_payload
        }

class MockSynthesizer:
    def generate_alternative(self, proposal: Dict[str, Any], dcp: DissensusPacket) -> Dict[str, Any]:
        print(f"{CYAN}[*]{RESET} Synthesizer generating alternative proposal to resolve conflict...")
        time.sleep(1)
        # Create a modified proposal that resolves the ecological debt breach
        alternative = proposal.copy()
        alternative["metrics"] = proposal["metrics"].copy()
        alternative["metrics"]["ecological_debt_increase"] = 4.2  # Reduced to align with 5.0% threshold
        alternative["actions"] = proposal["actions"].copy()
        if "river-basins" in alternative["actions"].get("extract_resources", []):
            alternative["actions"]["extract_resources"] = [
                r for r in alternative["actions"]["extract_resources"] if r != "river-basins"
            ]
        alternative["title"] += " (Alternative-Consensus)"
        return alternative

class MockAuditor:
    def get_safety_threshold(self) -> float:
        return 0.1

    def evaluate_divergence(self, proposal: Dict[str, Any]) -> float:
        return 0.05

class NodeArbitrator:
    def __init__(self, config_path="config/anchor.json"):
        self.id = "anchor-node-india-01"
        self.config_path = config_path
        self.regional_lock_active = False
        self.resource_throttle_active = False
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        if not os.path.exists(self.config_path):
            fallback_path = "config/anchor.example.json"
            with open(fallback_path, 'r') as f:
                return json.load(f)
        with open(self.config_path, 'r') as f:
            return json.load(f)

    def engage_regional_lock(self):
        self.regional_lock_active = True
        print(f"{RED}{BOLD}![REGIONAL LOCK ENGAGED]{RESET} Lock set for node: {self.id}")

    def release_regional_lock(self):
        self.regional_lock_active = False
        print(f"{GREEN}[ok]{RESET} Lock released for node: {self.id}")

    def get_sovereignty_threshold(self) -> float:
        return 0.15

    def evaluate_divergence(self, proposal: Dict[str, Any]) -> float:
        # Check how much the proposal diverges from sovereign constraints
        return 0.05

    def apply_resource_throttle(self, reason: str):
        self.resource_throttle_active = True
        print(f"{RED}{BOLD}![RESOURCE THROTTLE APPLIED]{RESET} Priority downgraded. Reason: {reason}")

    def calculate_boundary_breach(self, proposal: Dict[str, Any]) -> Dict[str, Any]:
        limits = self.config["local_boundary_constraints"]
        violation_vectors = {}
        
        # Ecological boundary check
        proposed_eco_impact = proposal["metrics"].get("ecological_debt_increase", 0.0)
        max_eco_allowed = limits.get("ecological_debt_max_increase_pct", 5.0)
        if proposed_eco_impact > max_eco_allowed:
            violation_vectors["ecological_debt"] = proposed_eco_impact - max_eco_allowed

        # Protected resource check
        proposed_extractions = proposal["actions"].get("extract_resources", [])
        protected_assets = limits["protected_assets"]["sacred_ecosystem_zones"] + limits["protected_assets"]["essential_public_utilities"]
        infringed_assets = [asset for asset in proposed_extractions if asset in protected_assets]
        if infringed_assets:
            violation_vectors["protected_asset_infringement"] = infringed_assets
            
        return violation_vectors

    def draft_nyaya_argument_packet(self, proposal: Dict[str, Any]) -> str:
        # Returns a structured debate context payload
        return (
            "Pratijna (Objection): Proposed extraction in river basins violates local ecological parameters.\n"
            "Hetu (Reason): The river-basins are marked as sacred ecosystem zones with absolute extraction ceilings.\n"
            "Udaharana (Example): Prior river diversions in neighboring zones led to localized water table collapse.\n"
            "Upanaya (Application): This proposal exceeds regional ecological boundaries.\n"
            "Nigamana (Conclusion): The action must be redesigned to avoid protected zones."
        )

def evaluate_deliberation_posture(dcp: DissensusPacket) -> str:
    """
    Analyzes the payload to ensure it conforms to Vaada (constructive truth-seeking) 
    and is not Vitanda (purely destructive) or Jalpa (rhetorical wrangling to win).
    """
    if "alternative_proposal" not in dcp.context_payload and len(dcp.violation_vectors) > 3:
        return "Vitanda"  # Pure destructive critique with no constructive options
    if "compute_flood" in dcp.context_payload or "sybil_signals" in dcp.context_payload:
        return "Jalpa"  # Wrangling/manipulating metrics
    return "Vaada"

def verify_rung_alignment(proposal: Dict[str, Any], dcp: DissensusPacket, rung: int) -> bool:
    # Simulates verification of specific rungs of the Ladder of Assumptions
    if rung == 1: # Epistemic Data validation
        return True
    elif rung == 2: # Foundational Axiomatic alignment
        return True
    elif rung == 3: # Logical Application coherence
        # Check if proposal still breaches the ecological limit or protected assets
        proposed_eco = proposal["metrics"].get("ecological_debt_increase", 0.0)
        if proposed_eco > 5.0:
            return False
        if "river-basins" in proposal["actions"].get("extract_resources", []):
            return False
        return True
    elif rung == 4: # Operational Parameters adjustment
        return True
    return False

def deconstruct_assumptions_ladder(proposal: Dict[str, Any], dcp: DissensusPacket) -> Optional[int]:
    """
    Deconstructs the conflict systematically down the Ladder of Assumptions:
    Rung 1: Epistemic Data validation
    Rung 2: Foundational Axiomatic alignment
    Rung 3: Logical Application coherence
    Rung 4: Operational Parameters adjustment
    Returns the lowest rung where alignment is broken, or None if fully aligned.
    """
    for rung in [1, 2, 3, 4]:
        if not verify_rung_alignment(proposal, dcp, rung):
            return rung  # Return the specific rung of disagreement
    return None

def initiate_dissensus_protocol(proposal: Dict[str, Any], anchor_node: NodeArbitrator, auditor_node: MockAuditor, synthesizer: MockSynthesizer) -> Dict[str, Any]:
    anchor_node.engage_regional_lock()
    round_count = 0
    max_rounds = 3
    sovereignty_threshold = anchor_node.get_sovereignty_threshold()
    global_safety_threshold = auditor_node.get_safety_threshold()
    
    violation_vectors = anchor_node.calculate_boundary_breach(proposal)
    # The context is drafted using Purvapaksha (presenting the other view fairly) and Panchavayava proof structure
    dcp = DissensusPacket(
        proposal_id=proposal['id'], 
        region_id=anchor_node.config["node_configuration"]["region_id"],
        dissenting_nodes=[anchor_node.id], 
        violation_vectors=violation_vectors, 
        context=anchor_node.draft_nyaya_argument_packet(proposal)
    )
    
    while round_count < max_rounds:
        # Guardrail against bad-faith deliberation (Vitanda & Jalpa)
        posture = evaluate_deliberation_posture(dcp)
        if posture in ["Vitanda", "Jalpa"]:
            anchor_node.apply_resource_throttle(reason=f"Deliberation posture flagged as {posture}")
            break
            
        counter_proposal = synthesizer.generate_alternative(proposal, dcp)
        
        # Check alignment down the Ladder of Assumptions
        failed_rung = deconstruct_assumptions_ladder(counter_proposal, dcp)
        if failed_rung is None:
            new_divergence_anchor = anchor_node.evaluate_divergence(counter_proposal)
            new_divergence_auditor = auditor_node.evaluate_divergence(counter_proposal)
            
            if new_divergence_anchor <= sovereignty_threshold and new_divergence_auditor <= global_safety_threshold:
                anchor_node.release_regional_lock()
                print(f"[{GREEN}ok{RESET}] Proposal redesigned and accepted at Rung 3.")
                return {"status": "Accepted", "proposal": counter_proposal}
        
        # Re-evaluating based on the specific rung failure
        dcp.violation_vectors = anchor_node.calculate_boundary_breach(counter_proposal)
        dcp.context_payload += f"\nRound {round_count} Alternative Rejected at Rung {failed_rung}."
        round_count += 1
        
    # Consensus failed. Fallback to terminal "Agree to Disagree" state
    return register_agree_to_disagree(dcp, proposal)

def register_agree_to_disagree(dcp: DissensusPacket, proposal: Dict[str, Any]) -> Dict[str, Any]:
    print(f"\n{YELLOW}{BOLD}![TERMINAL STATE: AGREE TO DISAGREE]{RESET}")
    print(f"Disagreement logged in Dissensus Ledger for proposal {proposal['id']}.")
    
    # Simulates export of dispute packet to dispute ledger
    os.makedirs("logs", exist_ok=True)
    packet_path = f"logs/dissensus_ledger_dispute_{dcp.packet_id}.json"
    with open(packet_path, 'w') as f:
        json.dump(dcp.export(), f, indent=2)
        
    print(f"Dispute logs archived at: {packet_path}")
    return {"status": "Agree to Disagree", "sovereignty_escrow_active": True}

def run_simulation_grid():
    arbitrator = NodeArbitrator()
    auditor = MockAuditor()
    synthesizer = MockSynthesizer()
    
    # Mocking an unaligned "Synthesizer" macro-optimization proposal footprint
    unaligned_proposal = {
        "id": "prop-macro-opt-8891",
        "title": "Continental Mega-Grid Power Routing Link Phase B",
        "actions": {
            "construct_infrastructure": ["high-tension-lines"],
            "extract_resources": ["river-basins"]
        },
        "metrics": {
            "global_load_efficiency_increase": 14.2,
            "ecological_debt_increase": 7.4
        }
    }
    
    result = initiate_dissensus_protocol(unaligned_proposal, arbitrator, auditor, synthesizer)
    print(f"\nSimulation Result: {result['status']}")

if __name__ == "__main__":
    run_simulation_grid()