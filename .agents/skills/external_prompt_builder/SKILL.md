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
   * Execute the Python prompt builder from the repository root:
     ```bash
     python scripts/build_external_prompt.py
     ```
2. **Retrieve the Standalone Prompt**:
   * Open the generated file: `external_sprint_prompt.md`.
   * Copy the entire contents of this file.
3. **Run the Critique on the External Chatbot**:
   * Paste the copied context into the target chatbot interface.
   * Verify that the chatbot acknowledges the multi-epistemic rules and task criteria.
4. **Capture the Output**:
   * Copy the chatbot's generated response (which contains the YAML metadata block, the 8 critique sections, and the Section 9 wiki contribution).
   * Save it to `docs/charter_evolution/critiques/` following the naming convention:
     `critique_[YYYYMMDD]_[MODEL]_[FOCUS]_v2.1.md`
5. **Clean Up**:
   * Add a row to `docs/charter_evolution/critiques/README.md` to update the logs.
