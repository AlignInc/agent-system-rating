# Revision memo: strengthen the L0-L5 logic while preserving the automotive analogy

## 1) Core decision: keep the automotive frame, but imitate the *logic* rather than only the numbering

The paper should explicitly state that the L0-L5 framework is adapted from the logic of driving automation: levels are assigned by **responsibility transfer** under a bounded **operational design domain**, not by model capability alone. In the agent setting, the core question becomes:

- who performs the **Business-State Task (BST)**,
- who performs **Context and Event Detection and Response (CEDR)** during execution,
- who owns **fallback / recovery responsibility** when the system reaches uncertainty or failure,
- and how wide the **Agent Operational Design Domain (A-ODD)** is.

This gives the paper a much harder logical spine.

## 2) The most important logical correction

### Current problem
The draft currently lets the empirical clustering appear to "motivate" the L0-L5 framework.

### Fix
Reverse the order:

1. Define L0-L5 **analytically** by responsibility transfer.
2. Use A2T as a **secondary diagnostic vector** for maturity, governance, and certifiability within a level.
3. Use the corpus and clustering only to show how current systems populate the framework and where governance gaps concentrate.

This mirrors driving automation much better: the level framework is normative and deployment-facing; the data are there to stress-test and populate it, not to generate it.

## 3) New primary constructs for the paper

Keep BST and A-ODD. Add two terms.

### BST (Business-State Task)
The end-to-end perception, reasoning, tool use, and write actions required to change real-world or digital business state.

### CEDR (Context and Event Detection and Response)
The detection of task-relevant digital/business context changes, failures, policy violations, tool errors, user interventions, and external events, and the selection of an appropriate response.

### A-ODD (Agent Operational Design Domain)
The bounded set of tools, permissions, data domains, policies, environments, and task conditions under which an agent is permitted to execute BSTs.

### MBRC (Minimal Business-Risk Condition)
The analog of minimal risk condition in driving automation: a safe degraded state that the system can reach without causing further business, legal, financial, or security harm. Examples: pausing execution, freezing credentials, preserving rollback artifacts, reverting drafts, switching to read-only mode, and escalating to a human owner.

## 4) Revised role of A2T

A2T should not define the level. It should diagnose whether a deployment is well-governed *at* that level.

Recommended sentence:

> L-levels classify the degree of responsibility transfer in the deployment. A2T scores characterize whether the deployment is adequately controlled, auditable, and governable at that level. The same nominal level can therefore contain both well-governed and poorly governed systems.

This is important because otherwise unsafe high-autonomy systems get pushed down into lower levels, which hides risk instead of exposing it.

## 5) Revised L0-L5 framework (drop the current weak "sufficient conditions" wording)

### Level-defining variables
A system's level should be assigned from four primary variables:

- **BST coverage**: how much of the end-to-end business-state task is delegated;
- **CEDR ownership**: whether the human or the system monitors the relevant operating context;
- **Fallback ownership**: who must recover the system when execution becomes unsafe or uncertain;
- **A-ODD breadth**: how bounded or open-ended the operating domain is.

### Revised Table 3 (recommended content)

| Level | Short name | BST coverage | Who owns CEDR? | Who owns fallback? | A-ODD condition | Canonical interpretation |
|---|---|---|---|---|---|---|
| L0 | Reference / no automation | No autonomous external state change | Human | Human | Not applicable | Read-only or advisory assistance |
| L1 | Assistance automation | Isolated bounded actions or deterministic macros | Human | Human immediately | Narrow tool/action scope | Automation assists but does not manage task execution |
| L2 | Partial task automation | Multi-step bounded workflow or partial BST automation | Human continuously | Human immediately | Bounded, sometimes implicit | System acts, but the human is still responsible for monitoring the execution context |
| L3 | Conditional agent automation | Entire task instance can be executed within an explicit A-ODD | System within A-ODD | Human on request / takeover ready | Explicit and bounded | System executes and monitors in-domain, but expects a human fallback receiver |
| L4 | High automation within A-ODD | Entire task instance can be executed within an explicit A-ODD | System within A-ODD | System reaches MBRC without immediate human intervention | Explicit and bounded | Governed autonomous subsystem |
| L5 | Institutionally governed full automation | Cross-domain or open-ended BST automation | System / institution | No session-specific human takeover dependency; accountability shifts to institutional process | No meaningful ODD ceiling, or socially/institutionally governed across domains | Theoretical endpoint |

## 6) Boundary rules that will make the paper much clearer

### L0 vs L1
Question: can the system autonomously change external state at all?
- No -> L0
- Yes, but only as isolated bounded actions under direct user initiation -> L1

### L1 vs L2
Question: does the system automate only isolated actions, or does it automate a multi-step part of the task?
- Isolated actions -> L1
- Multi-step bounded workflow / partial BST -> L2

### L2 vs L3 (this is the most important boundary)
Question: who is responsible for monitoring the task-relevant context during execution?
- If the human must continuously watch the system, detect deviations, and decide whether it remains safe to continue, it is still **L2**.
- If the system can monitor task-relevant context inside its A-ODD and only asks for human takeover when needed, it becomes **L3**.

### L3 vs L4
Question: if the human does not respond, can the system itself bring execution to an MBRC within its A-ODD?
- No -> L3
- Yes -> L4

### L4 vs L5
Question: is the system still bounded by an explicit A-ODD ceiling and a deployment-local governance shell?
- If yes, it remains L4.
- If the claimed autonomy is open-ended across domains and no session-specific fallback human is required in normal operation, then L5 becomes conceptually possible - but only with institutional governance.

## 7) Direct replacement text for the Abstract (middle portion)

Replace the middle logic with:

> We define the L0-L5 levels analytically, by responsibility transfer over the Business-State Task (BST), Context and Event Detection and Response (CEDR), fallback ownership, and Agent Operational Design Domain (A-ODD). We then use A2T as a six-axis diagnostic vector for governance and certifiability within a level, rather than as the level definition itself. Across a public-evidence corpus of 1,704 open-source projects and 53 closed-source products, we apply this framework to rate current systems and to identify recurring design profiles. Exploratory clustering is used to characterize how contemporary systems populate the design space, not to generate the L0-L5 taxonomy.

## 8) Direct replacement text for the contribution list

Suggested replacement:

1. A deployment-facing L0-L5 framework for agent systems, adapted from the logic of automation levels in safety-critical systems and defined by responsibility transfer over BST, CEDR, fallback, and A-ODD.
2. A2T, a six-axis diagnostic taxonomy for evaluating whether a deployment is adequately controlled and governable at its assigned autonomy level.
3. A machine-readable public-evidence corpus of 1,704 open-source projects and 53 named products, rated with evidence links, confidence tags, and autonomy assignments.
4. An empirical analysis showing how current systems populate the framework, including recurrent A2T profiles and a persistent governance gap at higher-autonomy deployments.
5. A deployment-facing certification workflow (ASAC) that separates nominal autonomy level from governance sufficiency.

## 9) Direct replacement text for Section 3.6 (Operational Mapping)

> A2T provides diagnostic detail, but the autonomy level is assigned from responsibility transfer rather than from an aggregate A2T score. We define a system's Business-State Task (BST) as the end-to-end perception, reasoning, tool use, and state-changing actions required to complete a real-world or digital task. We define Context and Event Detection and Response (CEDR) as the monitoring of task-relevant context, failures, policy violations, and external events during execution. We define Agent Operational Design Domain (A-ODD) as the bounded set of tools, permissions, data domains, policies, environments, and task conditions under which the system is permitted to execute BSTs. Finally, we define a Minimal Business-Risk Condition (MBRC) as a safe degraded state that the system can reach without causing further business, legal, financial, or security harm. The L0-L5 levels are assigned by who performs BST, who owns CEDR, who owns fallback, and how bounded the A-ODD is. A2T then characterizes whether a system deployed at that level has sufficient oversight, traceability, and governance to justify certification or conditional deployment.

## 10) Direct replacement text for Section 4.1 (currently too empty)

> ### 4.1 Operational Levels as Responsibility Transfer
> We adapt the logic of automation levels to agent systems by classifying deployments according to responsibility transfer rather than raw model capability. The key question is not only what the model can do, but who is responsible, during operation, for executing the Business-State Task (BST), monitoring task-relevant context and events (CEDR), and recovering the system when uncertainty, failure, or policy boundary conditions are encountered. This mirrors the role that monitoring responsibility, fallback, and operational design domain play in established automation taxonomies.
>
> In this framework, L0-L2 remain human-monitored regimes. At these levels, the system may assist or partially automate bounded task segments, but the human remains responsible for continuously monitoring the execution context and determining whether the system should continue. L3-L5 are system-monitored regimes. At these levels, the agent is not merely executing actions; it also assumes responsibility for in-domain context monitoring and only escalates or hands over when it reaches its designed operating limits.
>
> The distinction between L3 and L4 is fallback ownership. An L3 system can execute an entire task instance within its A-ODD, but it still requires a human takeover path when uncertainty or out-of-domain conditions arise. An L4 system, by contrast, must be able to reach a Minimal Business-Risk Condition (MBRC) within its A-ODD without depending on immediate human intervention. L5 remains the theoretical endpoint of the framework: cross-domain or open-ended automation whose effective constraints are institutional roles, accountable governance, and normative process rather than a bounded deployment-local control shell.

## 11) Figure 1: replace the placeholder with this caption and the corresponding text

### Caption
> **Figure 1.** Two-stage autonomy assessment pipeline. Public evidence is first coded into four primary responsibility variables - BST coverage, CEDR ownership, fallback ownership, and A-ODD breadth - to assign an L0-L5 autonomy level. The same evidence is then coded into the six A2T axes (capability, authority, oversight, traceability, risk, governance) to evaluate governance sufficiency, certification conditions, and within-level variation.

### One-paragraph reference in the body
> Figure 1 summarizes the central logic of the paper. Level assignment is performed before any clustering and does not depend on aggregate A2T similarity. The clustering analysis is instead used to characterize recurrent deployment profiles after level assignment, showing which combinations of authority, oversight, traceability, and governance are common in the present ecosystem.

## 12) Figure 2: replace the placeholder with this caption and the corresponding text

### Caption
> **Figure 2.** Validation workflow for the autonomy rubric. Phase 1 calibrates level boundaries using expert-anchored exemplars and Delphi rounds. Phase 2 applies multi-rater public-evidence grading to representative systems and estimates agreement on both level assignment and A2T axes. Phase 3 evaluates robustness through confidence filtering, threshold sensitivity, and resampling-based stability analyses. The results feed rubric revision and the release of the machine-readable corpus.

### One-paragraph reference in the body
> Figure 2 shows the intended validation path for the rubric. Because autonomy levels are meant to become a shared language rather than a one-off corpus description, the framework must be calibrated both conceptually and empirically: conceptually through anchored exemplars and expert threshold review, and empirically through repeated multi-rater grading and robustness analysis.

## 13) Direct replacement text for Section 4.5 (Why L5 remains a theoretical endpoint)

> L5 is retained not as a rhetorical flourish but as the logical endpoint of the framework. In the present formulation, L5 is not simply "more capable L4." It denotes a regime in which open-ended or cross-domain BST automation is no longer bounded by a narrow A-ODD and no longer depends on a session-specific human fallback receiver in normal operation. At that point, accountability can no longer be represented only by local tool gating, logs, or UI checkpoints. It must be expressed through institutional role allocation, auditable governance processes, and durable normative constraints.
>
> Our corpus does not provide a public-evidence case that satisfies this standard. Some systems expose unusually broad actuation surfaces, but public documentation still describes productized execution surfaces rather than institutionally governed, open-ended automation. Retaining L5 is therefore theoretically necessary for framework completeness while remaining empirically conservative about current deployments.

## 14) Direct replacement text for Section 5.3 (ASAC)

> We define ASAC as a deployment-facing certification workflow that separates **nominal autonomy level** from **governance sufficiency at that level**. The workflow has five stages: (1) scope the target system and its A-ODD; (2) collect the evidence package, including tool inventory, IAM mapping, oversight policy, audit-log schema, threat model, and ownership records; (3) assign an L0-L5 level from BST, CEDR, fallback, and A-ODD; (4) score A2T to evaluate whether the deployment is adequately controlled for operation at that level; and (5) issue a decision - pass, conditional pass, fail, or unrated - together with conditions, expiry, and recertification triggers.
>
> This separation is important. A poorly governed high-autonomy system should not be relabeled as a lower-autonomy system; it should be recognized as a high-autonomy deployment that fails, or only conditionally passes, certification at that level.

## 15) Stronger methods section (if you want the middle to be more complex)

Recommended methodological redesign:

1. **Primary rule-based level assignment** from BST/CEDR/fallback/A-ODD.
2. **Secondary A2T scoring** on the six axes.
3. **Expert calibration** using anchored exemplars and Delphi rounds.
4. **Inter-rater reliability** on a held-out stratified subset.
5. **Threshold sensitivity analysis** for boundary cases.
6. **Ordinal cumulative-link models** to test whether higher levels are associated with increasing authority and governance demands.
7. **Latent class / clustering analysis** on A2T vectors to discover within-level empirical profiles.
8. **Confidence-filtered robustness analysis** to show that results hold when low-confidence public-evidence cases are excluded.

This gives you a much richer technical middle without sacrificing the clarity of the L0-L5 logic.

## 16) What the final paper should claim - and what it should stop claiming

### Stronger claims to make
- The paper proposes a **shared deployment language** for work-capable agent systems.
- The levels classify **responsibility transfer**, not model intelligence.
- A2T diagnoses whether systems at a given level are governable and certifiable.
- The corpus shows that current systems cluster heavily in human-monitored and weakly governed regions.

### Claims to avoid
- Do not say the clustering "discovers" the L0-L5 framework.
- Do not make level assignment depend directly on aggregate A2T score.
- Do not let weak governance mechanically push a deployment into a lower autonomy level.
- Do not present product packaging tiers as if they are the same thing as autonomy levels.

## 17) One sentence that should become the paper's backbone

> In agent systems, autonomy level is the degree of responsibility transfer over task execution, context monitoring, fallback, and operating-domain compliance - not a synonym for model capability, and not a proxy for governance quality.

