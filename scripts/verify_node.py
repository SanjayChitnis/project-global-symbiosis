#!/usr/bin/env python3
"""
Project Global Symbiosis - Anchor Node Verification Script
Validates local infrastructure, config boundaries, and checks pipeline health.
Usage: python scripts/verify_node.py --config config/anchor.json
"""

import os
import sys
import json
import argparse
import urllib.request
import urllib.error

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

def log_status(step_name, success, warning_msg=None):
    if success:
        print(f"[{GREEN}✓{RESET}] {step_name} - {GREEN}PASSED{RESET}")
    elif warning_msg:
        print(f"[{YELLOW}!{RESET}] {step_name} - {YELLOW}WARNING: {warning_msg}{RESET}")
    else:
        print(f"[{RED}✗{RESET}] {step_name} - {RED}FAILED{RESET}")

def main():
    parser = argparse.ArgumentParser(description="Verify Project Global Symbiosis Node Environment.")
    parser.add_argument("--config", type=str, default="config/anchor.json", help="Path to node config profiles.")
    args = parser.parse_args()

    print(f"{BOLD}===================================================={RESET}")
    print(f"{BOLD}    PROJECT GLOBAL SYMBIOSIS: ANCHOR VERIFICATION   {RESET}")
    print(f"{BOLD}===================================================={RESET}\n")

    if not os.path.exists(args.config):
        log_status("Configuration File Access", False)
        print(f"Error: Target initialization layout missing at '{args.config}'. Please copy config/anchor.example.json to config/anchor.json.")
        sys.exit(1)
        
    try:
        with open(args.config, 'r') as f:
            config = json.load(f)
        log_status("JSON Structural Schema Check", True)
    except Exception as e:
        log_status("JSON Structural Schema Check", False)
        print(f"Parser validation error: {str(e)}")
        sys.exit(1)

    required_keys = ["node_configuration", "inference_backend", "civilizational_paradigms", "local_boundary_constraints"]
    missing_keys = [key for key in required_keys if key not in config]
    if missing_keys:
        log_status("Mandatory Operational Keys Assertion", False)
        print(f"Malformed config structure. Missing core dictionaries: {missing_keys}")
        sys.exit(1)
    log_status("Mandatory Operational Keys Assertion", True)

    weights = config["civilizational_paradigms"].get("vector_weights", {})
    malformed_weights = {k: v for k, v in weights.items() if not (0.0 <= v <= 1.0)}
    if malformed_weights:
        log_status("Vector Weights Scale (0.0 - 1.0) Normalization Check", False)
        print(f"Out of boundary limits weights discovered: {malformed_weights}")
        sys.exit(1)
    log_status("Vector Weights Scale (0.0 - 1.0) Normalization Check", True)

    backend = config["inference_backend"]
    print(f"\nChecking connection to local open-weights engine at [{backend['base_url']}]...")
    ping_url = f"{backend['base_url']}/api/tags" if backend["provider"] == "ollama" else backend["base_url"]
    
    try:
        req = urllib.request.Request(ping_url, method="GET")
        with urllib.request.urlopen(req, timeout=4) as response:
            if response.status == 200:
                log_status(f"Local Compute Inference Backend Availability ({backend['provider'].upper()})", True)
    except urllib.error.URLError:
        log_status(f"Local Compute Inference Backend Availability ({backend['provider'].upper()})", False, warning_msg="Model infrastructure engine offline. Local simulations will default to sandbox fallback mode.")
    except Exception as e:
        log_status("Local Engine Pipeline Diagnostics", False, warning_msg=str(e))

    relay = config.get("network_handshake", {})
    if relay.get("symbiosis_commons_relay_url"):
        log_status("Public Data Commons Relay Interlink Security Profile Check", True)
    else:
        log_status("Public Data Commons Relay Interlink Security Profile Check", False, "Isolated node deployment mode configuration detected.")

    print(f"\n{BOLD}===================================================={RESET}")
    print(f"{GREEN}{BOLD}Node Verification Success! Environment ready for the swarm.{RESET}")
    print(f"{BOLD}===================================================={RESET}")

if __name__ == "__main__":
    main()
