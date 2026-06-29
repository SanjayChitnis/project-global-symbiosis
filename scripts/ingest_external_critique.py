import os
import re
import yaml
import json
import datetime
import sys

def sanitize_name(text):
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9]+', '_', text)
    return text.strip('_')

def main():
    print("Reading external chatbot response from standard input...")
    print("Paste your critique below and press Ctrl+D (Linux/macOS) or Ctrl+Z followed by Enter (Windows) to complete:")
    
    raw_content = sys.stdin.read()
    if not raw_content.strip():
        print("Error: Input is empty.")
        sys.exit(1)
        
    # Find YAML frontmatter
    # Format: starts with --- and ends with ---
    match = re.search(r'^---\s*\n(.*?)\n---\s*\n', raw_content, re.DOTALL)
    if not match:
        print("Error: Could not find valid YAML metadata block bounded by '---'.")
        sys.exit(1)
        
    yaml_text = match.group(1)
    try:
        metadata = yaml.safe_load(yaml_text)
    except Exception as e:
        print(f"Error parsing YAML metadata: {e}")
        sys.exit(1)
        
    # Validate required fields
    run_metadata = metadata.get('run_metadata', metadata)
    model_id = run_metadata.get('model_id')
    focus = run_metadata.get('critique_focus', run_metadata.get('focus', 'comprehensive'))
    prompt_version = run_metadata.get('prompt_version', 'v2.1')
    
    if not model_id:
        print("Error: 'model_id' is missing in YAML metadata.")
        sys.exit(1)
        
    # Sanitize naming parameters
    clean_model = sanitize_name(model_id)
    clean_focus = sanitize_name(focus)
    date_str = datetime.datetime.now().strftime("%Y%m%d")
    
    # Construct filename
    filename = f"critique_{date_str}_{clean_model}_{clean_focus}_{prompt_version}.md"
    target_dir = os.path.join("docs", "charter_evolution", "critiques")
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, filename)
    
    # Write critique file
    with open(target_path, "w", encoding="utf-8") as f:
        f.write(raw_content)
    print(f"\n[✓] Critique successfully written to: {target_path}")
    
    # Generate MANIFEST.json
    manifest = {
        "prompt_version": prompt_version,
        "baseline_version": run_metadata.get('baseline_version', 'v1.2'),
        "run_id": clean_model[:6] + date_str,
        "timestamp": datetime.datetime.now(datetime.UTC).isoformat(),
        "model_id": model_id,
        "critique_focus": focus,
        "prior_critiques_ingested": run_metadata.get('prior_critiques_ingested', []),
        "epistemic_profiles_invoked": run_metadata.get('profiles_invoked', [])
    }
    
    manifest_name = f"MANIFEST_critique_{date_str}_{clean_model}_{clean_focus}_{prompt_version}.json"
    manifest_path = os.path.join(target_dir, manifest_name)
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"[✓] Manifest successfully written to: {manifest_path}")
    
    # Auto-update critiques index (docs/charter_evolution/critiques/README.md)
    index_path = os.path.join(target_dir, "README.md")
    if os.path.exists(index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            index_content = f.read()
            
        profiles_list = [p.get('name', p) for p in run_metadata.get('profiles_invoked', [])]
        profiles_str = ", ".join(profiles_list) if profiles_list else "None"
        tensions_count = len(run_metadata.get('blocking_tensions_flagged', []))
        
        # New log entry row
        log_row = f"| W1-XX | {datetime.datetime.now().strftime('%Y-%m-%d')} | {model_id} | {focus.capitalize()} | {profiles_str} | {tensions_count} | [{filename}]({filename}) |"
        
        # Insert row after table header marker or at end of log section
        # Locate table header
        table_pattern = r"(\| # \| Date \| Model \| Focus \| Profiles Invoked \| Blocking Tensions \| File \|\n\|---|---|---|---|---|---|---|)"
        if re.search(table_pattern, index_content):
            new_index_content = re.sub(
                table_pattern,
                f"\\1\n{log_row}",
                index_content,
                count=1
            )
            with open(index_path, "w", encoding="utf-8") as f:
                f.write(new_index_content)
            print("[✓] Autodetected table: Added row to critiques index README.md")
        else:
            print("[Warning] Could not locate log table to auto-insert index row. Please update critiques/README.md manually.")

if __name__ == "__main__":
    main()
