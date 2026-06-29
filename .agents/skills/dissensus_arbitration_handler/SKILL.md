---
name: dissensus-arbitration-handler
description: Coordinates the Polycentric Arbitration Mesh (PAM) and manages the Dissensus Protocol escalation loop.
---
# Dissensus Arbitration Handler Skill

Use this skill when a local Anchor node, community comment, or Auditor model flags a proposal with a `blocks-consensus` tag. This skill ensures the dispute is routed, debated, and documented according to the [Charter of Operations](file:///d:/project-global-symbiosis/docs/governance/CHARTER_OF_OPERATIONS.md).

## 🚀 Execution Steps

### Step 1: Detect and Parse Frictions
* Parse the dissenting issue or PR.
* Identify the specific vector of friction (e.g., Subsidiarity vs. Biospheric boundaries) and extract the core conflicting axioms.
* Tag the issue `unresolved-tension` and `blocks-consensus`.

### Step 2: Bootstrapping Asymmetric Async Depositions
* Generate 3 targeted "friction questions" tailored to the specific conflict.
* Assist the steward in requesting short depositions (recorded audio, transcriptions, or brief text statements) from 3-5 experts representing opposing epistemic profiles.
* Transcribe the inputs and translate them into Git-compatible draft PRs (alternative options A, B, etc.).

### Step 3: Convoke rotating Panel (PAM Sortition)
* Select a rotating panel of 3-5 panelists from the Deliberation Circle list.
* Ensure balance: draw at least one member from the socio-cultural domain and one from the technical/game-theoretic domain.
* Present the panel with the synthesis and the alternative draft diffs.

### Step 4: Run Quadratic Voting (QV) Calculations
* Request each panelist to allocate their 16 Voting Credits.
* Calculate the credit cost for each panelist's votes using the quadratic formula:
  $$\text{Credits} = V^2$$
* Check for vetoes (any panelist casting $V = -4$ using all 16 credits).
* Sum the quadratic votes ($\sum V$).
  - If $\sum V > 0$ and no veto occurs, merge the winning option to the charter.
  - If a veto occurs or results are split, escalate to the *Dissensus Ledger*.

### Step 5: Log to Dissensus Ledger
* If the tension is preserved, create or append an entry to `/docs/governance/dissensus_ledger.md`.
* Include:
  - Vector of friction
  - Minority opinion
  - Game-theoretic risks
  - Phase 2 telemetry monitoring indicators
* Keep the regional lock of the dissenting local Anchor active so it can bypass the global proposal while other nodes proceed.
