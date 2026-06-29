# 📚 Literature Survey: Pluralistic AI Alignment & Polycentric Coordination

This literature survey maps the academic foundations, prior work, and technical boundaries of **Project Global Symbiosis**. It details how the project builds on, overlaps with, and departs from existing state-of-the-art frameworks in AI alignment, decentralized governance, and social choice theory to prevent redundant development and establish clear intellectual lineage.

---

## 1. Comparative Analysis Matrix

| Prior Work / Framework | Core Approach | Overlaps with Project Global Symbiosis | Novelty / Key Departures of Project |
| :--- | :--- | :--- | :--- |
| **Constitutional AI (CAI)** *(Bai et al., Anthropic, 2022)* | Trains models to conform to a single set of written ethical principles (a "constitution") via critique and revision loops. | Uses an explicit baseline document of intent (the Polycentric Charter) to set agent vector limits. | CAI enforces a *monocultural*, centralized constitution. Project Global Symbiosis explicitly rejects single-value homogenization, utilizing a **Dissensus Protocol** to preserve local ethical divergence. |
| **Collective Constitutional AI** *(Anthropic, 2023; OpenAI Democratic Inputs)* | Crowdsources constitutional rules or alignment parameters through public surveys, deliberation, and consensus algorithms. | Incorporates multi-stakeholder feedback to calibrate the primary vector space boundaries. | Collective CAI aggregates input to produce a single, compromise-driven model. Our project maintains **decentralized, local community nodes ("Anchors")** that govern themselves under local sovereign constraints. |
| **Pluralistic AI Alignment (Overton / Steerable)** *(Sorensen et al., 2024; Kirk et al., 2023)* | Models represent a distribution of values (Overton window) or allow user-directed steering toward specific cultural norms. | Rejects the "one-size-fits-all" majoritarian compromise, designing for diverse value systems. | Prior works model pluralism as API variables or prompt weights. This project structures pluralism *institutionally* through the **Polycentric Arbitration Mesh (PAM)**, making dissent an algorithmic lock. |
| **Polycentric Governance** *(Elinor Ostrom, 2010)* | Decentralized governance of common-pool resources via multiple independent, overlapping decision-making centers. | Operates as a peer-to-peer network of local nodes coordinating resource routing without a central authority. | Ostrom's work focuses on physical resource pools (waterways, forests). This project translates polycentricity to **informational commons, cognitive liberty, and AI compute routing**. |
| **Radical Markets / Social Choice** *(Glen Weyl & Eric Posner, 2018)* | Aggregates human preferences using Quadratic Voting (QV) to reflect the intensity of opinions, avoiding majoritarian tyranny. | Integrates Quadratic Voting into the arbitration phase when resolving structural system tensions. | Weyl's social choice models operate on human political markets. We embed QV directly into a **tripartite human-AI network**, using it to weight expert panel feedback inside the Dissensus Protocol. |
| **Deliberative Mini-Publics & Sortition** *(Fishkin, 2009)* | Selects representative citizen panels via sortition (random selection) to deliberate on complex public policy issues. | Utilizes sortition to form rotating panels of human domain experts to arbitrate persistent systemic tensions. | Traditional sortition focuses on human legislative consultation. Our project pairs sortition with **adversarial AI auditing waves** that stress-test proposals before panels convene. |

---

## 2. Foundational Research Dimensions

### I. Constitutional AI & Pluralistic Value Alignment
Anthropic's pioneering work in **Constitutional AI (CAI)** demonstrated that models can self-correct by critiquing their own outputs against a set of predefined principles. However, CAI assumes a cohesive ethical substrate. When applied globally, it struggles with value colonisation, where dominant tech-hub values overwrite regional, indigenous, or traditional ethics. 

Recent research on *pluralistic alignment* (Sorensen et al., 2024) outlines three models:
1.  **Steerably Pluralistic**: Individual customization.
2.  **Overton Pluralistic**: Representing a range of acceptable views.
3.  **Distributionally Pluralistic**: Matching population distributions.

**Project Global Symbiosis** builds on this by implementing **steerability at the node level (Anchors)** and **Overton representation at the global level (Synthesizers & Auditors)**, ensuring that local sovereignty is hardcoded into the network boundaries rather than left to the discretion of a centralized API provider.

### II. Ostrom's Polycentricity and the Commons
Elinor Ostrom's Nobel-winning research proved that local communities can successfully manage shared resources without state coercion or private privatization, provided they establish clear boundaries, local rules, monitoring, and graduated sanctions.

This project translates Ostrom's design principles into the digital and cognitive era:
*   *Common-Pool Resource*: Global information routing, compute allocation, and ecological carrying capacity.
*   *Conflict Resolution Mechanisms*: The **Polycentric Arbitration Mesh (PAM)** and **Dissensus Protocol**, which ensure local nodes retain veto power (sovereignty locks) over global optimizations that breach local limits.

### III. Social Choice & Quadratic Voting
Social choice theory explores how to aggregate individual preferences into a collective decision. **Quadratic Voting (QV)** solves the majoritarian bias (where 51% of voters can exploit 49% even if the 49% feel intensely about the issue) by letting participants buy votes using quadratic costs ($1 \text{ vote} = 1 \text{ credit}$, $2 \text{ votes} = 4 \text{ credits}$, $3 \text{ votes} = 9 \text{ credits}$).

Inside the **Polycentric Arbitration Mesh (PAM)**, QV is utilized as the terminal arbitration mechanism when the **Ladder of Assumptions** deconstruction proves that a tension is irreconcilable but requires coordinated systemic action. This prevents global "Synthesizers" from overriding local "Anchors" on high-intensity cultural or ecological limits.

---

## 3. Deliberative Ethics: Nyaya Vaada vs. Western Sophistry
A key gap in existing AI deliberation projects (like Collective CAI) is the lack of formal debate ethics. Traditional online systems quickly devolve into polarization, metric-manipulation, or destructive arguments.

Project Global Symbiosis bridges this gap by integrating the **Nyaya school of epistemology (vaada rules)**:
*   **Vaada (Honest Deliberation)**: A debate conducted in good faith using the five-part syllogism (*Panchavayava*) to find truth.
*   **Jalpa (Wrangling/Sophistry)**: Debating merely to win, manipulating definitions, or flooding the system. Flags resource throttles.
*   **Vitanda (Destructive Cavil)**: Critiquing a proposal with no interest in offering an alternative. Triggers immediate escalation halts.

By codifying these 2000-year-old rules into code (inside [dissensus_engine.py](../../scripts/dissensus_engine.py)), the project enforces constructive deliberation.

---

## 4. References & Academic Citations

1.  **Bai, Y. et al. (2022).** *Constitutional AI: Harmlessness from AI Feedback.* arXiv preprint arXiv:2212.08073.
2.  **Sorensen, T. et al. (2024).** *Pluralistic Alignment in Large Language Models.* arXiv preprint arXiv:2402.0507.
3.  **Ostrom, E. (2010).** *Beyond Markets and States: Polycentric Governance of Complex Economic Systems.* American Economic Review, 100(3), 641-72.
4.  **Weyl, G., & Posner, E. (2018).** *Radical Markets: Uprooting Capitalism and Democracy for a Just Society.* Princeton University Press.
5.  **Fishkin, J. S. (2009).** *When the People Speak: Deliberative Democracy and Public Consultation.* Oxford University Press.
6.  **Anthropic (2023).** *Collective Constitutional AI: Crowdsourcing AI Constitution.* Anthropic Research Blog.
7.  **Kirk, H. R. et al. (2023).** *The Polyphony of Values: Pluralistic Alignment via Multi-Objective Reinforcement Learning.* NeurIPS Workshop on Social Choice.
