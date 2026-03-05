# A Systematic Literature Review and Certifiable L0–L5 Automation/Autonomy Rating for Enterprise AI Systems

## Executive Summary

Enterprise AI has shifted from **read-only, conversational retrieval** toward **agentic systems** that plan, call tools, and can change real operational state—turning “model errors” into “business incidents.” citeturn1search1turn4search3turn4search1 This paper draft proposes a **certifiable, reproducible automation/autonomy rating** that teams can use to (a) communicate system maturity, (b) calibrate human oversight, and (c) align governance controls with risk.

Our contributions are:

- **E‑A2T** (Enterprise AI Autonomy & Accountability Taxonomy): a **multi-dimensional, measurable** taxonomy spanning **Capability**, **Authority/Authorization**, **Oversight/Sign-off**, **Traceability/Auditability**, **Risk/Blast Radius**, and **Governance/Org Form** (six axes). citeturn2search0turn2search3turn10search3turn1search1  
- **L0–L5 rating** for enterprise AI automation maturity, **inspired by the driving-automation L0–L5 concept** widely communicated by entity["organization","American Automobile Association","usa automobile association"] and standardized in entity["organization","SAE International","automotive standards body"]’s J3016 taxonomy; we adapt the *human responsibility transfer* logic to enterprise AI systems. citeturn3search18turn3search25turn3search2  
- A **systematic literature review protocol** (PRISMA 2020 or equivalent) and an explicit **coding schema** to derive E‑A2T from prior work on levels of automation, human oversight, agentic harms, governance, and auditability. citeturn0search0turn0search12turn12search0turn10search3  
- A certifiable “**AI System Automation Certificate**” scheme: evidence requirements, thresholds, recertification, and audit-log expectations aligned with entity["organization","National Institute of Standards and Technology","us standards agency"] AI RMF, EU AI Act record‑keeping, and ISO/IEC standards. citeturn2search0turn2search1turn2search2turn3search1  
- A **pilot public-evidence inventory** of major commercial and open-source systems with **E‑A2T scoring + L0–L5 assignment** based on publicly accessible documentation (explicitly limited by the absence of private internal data). citeturn4search3turn4search1turn5search1turn7search0  

Search date for the systematic review protocol: **2026‑03‑06 (Asia/Taipei)**. citeturn0search0

## Abstract

**Background.** Enterprise AI systems are increasingly “agentic”: they can plan multi-step tasks, call tools, and act on external systems—raising new governance and HCI challenges around human oversight, auditability, and responsibility. citeturn1search1turn10search1turn12search0  
**Objective.** We propose a certifiable automation/autonomy rating for enterprise AI systems: (1) a multi-dimensional, measurable taxonomy (E‑A2T) and (2) an L0–L5 maturity rating that operationalizes autonomy as a deployment decision shaped by capability, authorization, oversight, traceability, and blast radius. citeturn1search0turn1search3turn2search0  
**Methods.** We specify a PRISMA 2020-aligned systematic review protocol across arXiv, ACM DL, IEEE Xplore, Scopus, and Web of Science (search date: 2026‑03‑06), plus a reproducible coding sheet and synthesis procedure (thematic analysis + structured card-sorting + clustering). citeturn0search0turn9search0  
**Results.** We introduce E‑A2T (six axes) and an L0–L5 mapping inspired by driving automation taxonomies. citeturn3search25turn3search2 We provide a pilot inventory of representative commercial/open-source systems scored using public evidence and propose a two-path validation plan (Delphi + multi-rater public-evidence grading) with agreement statistics (Cohen’s κ, Fleiss’ κ, weighted κ). citeturn9search1turn9search6turn9search11  
**Contribution.** This draft provides a CHI-ready blueprint for reproducible autonomy measurement and certification in enterprise AI deployments.

**Author Keywords:** enterprise AI; agentic systems; autonomy levels; governance; HITL; auditability; PRISMA; certification  
**CCS Concepts:** Human-centered computing → Human-computer interaction (HCI); Computing methodologies → Artificial intelligence; Security and privacy → Software security engineering; Applied computing → Enterprise computing

## Introduction

Enterprise AI is undergoing a structural transition: from conversational assistants that **generate content** to systems that **take actions** (e.g., tool calls, workflow execution, cross-system updates). citeturn1search1turn10search1turn4search1 In this transition, “autonomy” is not merely a model capability; it is co‑produced by the model, product design, tooling constraints, human oversight policies, and organizational governance. citeturn1search2turn1search3turn1search0

Existing levels-of-automation work in human factors and HCI established that allocating function and control between human and machine is a design problem with tradeoffs (workload, vigilance, situation awareness, mode confusion). citeturn0search12turn0search6 Contemporary agentic AI systems amplify those tradeoffs because tool access introduces both **utility** and **attack surface** (e.g., indirect prompt injection in tool-integrated agents). citeturn12search6turn12search2turn12search1 Meanwhile, governance guidance for agentic AI emphasizes lifecycle responsibilities, safe operations, and accountability—yet enterprise teams still lack a broadly adopted, **measurable, certifiable** maturity rating that integrates permission boundaries, sign-off controls, and auditability into one operational scheme. citeturn1search1turn2search0turn2search1

This paper draft proposes:

1) **E‑A2T**: a **six-axis taxonomy** to score “enterprise autonomy maturity” as a vector rather than a single scalar.  
2) **L0–L5**: a **single headline rating** for communication and certification, inspired by the driving automation L0–L5 narrative (clear handoff of responsibility), but adapted to enterprise AI systems (handoff of business-state responsibility). citeturn3search25turn3search18turn3search2  
3) A certifiable audit-and-evidence program: “AI System Automation Certificate.”

## Related Work

We synthesize five research lineages that motivate E‑A2T and the L0–L5 rating.

**Levels of automation and human oversight.** Foundational models of automation levels and function allocation emphasize that automation should be characterized by *which functions are automated and to what extent*, not merely whether a system is “autonomous.” citeturn0search12turn0search9 entity["people","Raja Parasuraman","human factors researcher"] and colleagues formalized “types and levels of automation” across stages such as information acquisition, analysis, decision, and action. citeturn0search12 entity["people","Mica R. Endsley","human factors researcher"] further synthesized decades of findings into an oversight model highlighting out‑of‑the‑loop risks and design interventions for human–autonomy systems. citeturn0search6

**Agentic AI autonomy as a design decision.** A recent autonomy framework defines “levels of autonomy for AI agents” via user roles (operator → observer) and explicitly argues that autonomy can be treated as a deliberate design choice distinct from capability and environment. citeturn1search0

**Measuring autonomy in practice and via code inspection.** Empirical measurement approaches are emerging: (a) large-scale analysis of interactive tool-using sessions that operationalize autonomy via observable interaction patterns and tail behaviors; citeturn1search2turn1search31 and (b) static, code-based scoring of orchestration code along dimensions such as impact and oversight to avoid costly runtime evaluation. citeturn1search3 These motivate our “public-evidence scoring” and our proposed certification inputs.

**Governance, auditability, and record-keeping.** Internal algorithmic auditing frameworks argue that accountability gaps persist because post-hoc traceability is difficult without embedded documentation and process controls across the system lifecycle. citeturn10search3 For enterprise AI, auditability increasingly intersects with regulation: EU AI Act record-keeping requires automatic logging for high-risk AI systems to support traceability and post-market monitoring. citeturn2search1turn3search4 Standards and frameworks such as AI RMF 1.0 and ISO/IEC 42001 and 23894 formalize risk management and governance expectations. citeturn2search0turn2search2turn3search1

**Agentic harms and security.** Work on “harms from increasingly agentic systems” identifies characteristics (goal-directedness, directness of impact, long-term planning, underspecification) associated with higher agency and novel harms, motivating our explicit **Risk/Blast Radius** axis. citeturn12search0 Security resources and benchmarks show that tool-integrated agents can be vulnerable to prompt injection and data exfiltration, motivating operational controls such as tool governance, least privilege, and HITL gating. citeturn12search6turn12search1

**Literature matrix (representative, not exhaustive).** The following table is a compact, CHI-friendly view of “load-bearing” sources used to derive E‑A2T. (The full coded bibliography would be generated by running the systematic review protocol and populating the coding CSV in Appendix.)

| Work | Type | Empirical | Key contribution to this paper |
|---|---|---:|---|
| PRISMA 2020 | Reporting guideline | Yes | Reproducible systematic review reporting structure. citeturn0search0 |
| Parasuraman et al. 2000 (LOA types/levels) | Model/overview | Yes | Multi-stage automation allocation; motivates multi-dimensional framing. citeturn0search12 |
| Endsley 2017 (oversight model) | Model/overview | Yes | Human oversight risks; informs Oversight axis and HCI implications. citeturn0search6 |
| Feng et al. 2025 (agent autonomy levels) | Taxonomy/proposal | Limited | Autonomy as design decision; inspires certificate concept but is single-axis. citeturn1search0 |
| Cihon et al. 2025 (code inspection autonomy) | Method | Yes | Observable “impact/oversight” via orchestration code; informs cert inputs. citeturn1search3 |
| Anthropic 2026 (autonomy in practice) | Measurement study | Yes | Empirical autonomy signals; motivates post-deployment monitoring. citeturn1search2 |
| OpenAI 2023 (governing agentic AI systems) | Official report | Yes | Roles/responsibilities and practices; informs governance controls. citeturn1search1turn1search5 |
| Chan et al. 2023 (agentic harms) | Risk analysis | Yes | Agency characteristics and harms; informs Risk/Blast Radius axis. citeturn12search0 |
| EU AI Act record-keeping (Art. 12) | Regulation | N/A | Logging/traceability obligation; informs Traceability axis requirements. citeturn2search1turn3search4 |
| NIST AI RMF 1.0 | Framework | N/A | Risk functions (Govern/Map/Measure/Manage); informs certificate mapping. citeturn2search0 |
| W3C PROV-DM | Standard | N/A | Provenance data model; informs audit log schema requirements. citeturn2search3 |
| OWASP Top 10 for LLM Apps | Security guidance | N/A | Threat catalog emphasizing prompt injection & excessive agency. citeturn12search1 |
| InjecAgent | Benchmark | Yes | Tool-integrated agent prompt injection evaluation; motivates controls. citeturn12search6 |
| Amershi et al. 2019 (Human-AI guidelines) | HCI guidelines | Yes | Interaction guidelines; informs oversight UX and user expectations. citeturn12search3 |

## Methods

### Systematic literature review protocol

We specify a PRISMA 2020-aligned process, recorded as of **2026‑03‑06**. citeturn0search0

**Databases.** arXiv, ACM Digital Library, IEEE Xplore, Scopus, Web of Science (WOS).  
**Keyword groups.**  
- autonomy levels; levels of automation; adjustable autonomy  
- AI system maturity; automation rating; enterprise AI  
- human-in-the-loop; oversight; approval; sign-off  
- governance; auditability; traceability; provenance  
**Time range.** Unbounded (all years; date of execution recorded). citeturn0search0

**Inclusion criteria.**  
(1) Proposes or evaluates automation/autonomy levels or controllable autonomy; or  
(2) Addresses agentic AI governance, oversight, auditability, or risk; or  
(3) Provides measurable indicators, benchmarks, or certification-like processes relevant to enterprise deployment. citeturn1search0turn1search3turn2search0

**Exclusion criteria.**  
(1) Pure model capability papers without autonomy/oversight/audit implications;  
(2) Opinion pieces without operational definitions (may remain as background only);  
(3) Duplicates, non-English where no translation is feasible for coding (but metadata retained). citeturn0search0

### Search strings and search-count table

Because ACM DL / IEEE Xplore / Scopus / WOS may restrict automated access and often require institutional authentication, search counts can be **partially auto-collected** (e.g., via arXiv API) and **otherwise must be manually exported**. We provide copyable queries and a counting procedure.

**arXiv counting.** arXiv’s API returns `<opensearch:totalResults>` for a query, enabling reproducible counts. citeturn11search0turn11search2

**Search counts (to be populated by the authors at submission time).**

| Database | Query (copyable; see Appendix) | Records found | Notes |
|---|---|---:|---|
| arXiv | S1–S6 | Auto via API | Use totalResults in Atom feed. citeturn11search0 |
| ACM DL | S1–S6 | Manual | Export BibTeX/CSV; record count, date, filters. |
| IEEE Xplore | S1–S6 | Manual | Export results; record search fields and filters. |
| Scopus | S1–S6 | Manual | Institutional access typically required. |
| Web of Science | S1–S6 | Manual | Institutional access typically required. |

**PRISMA flow diagram (template).**

```mermaid
flowchart TD
  A[Records identified from databases\narXiv: __\nACM DL: __\nIEEE Xplore: __\nScopus: __\nWOS: __] --> B[Deduplicated records: __]
  B --> C[Title/abstract screened: __]
  C --> D[Excluded (title/abstract): __]
  C --> E[Full-text assessed for eligibility: __]
  E --> F[Excluded (full-text): __ with reasons]
  E --> G[Included studies for coding: __]
```

### Coding, synthesis, and taxonomy construction

We propose a mixed-method derivation:

1) **Thematic analysis** to identify recurring autonomy/governance constructs and failure modes. citeturn9search0  
2) **Structured card sorting** with experts to refine axis names and boundary cases. (Reported via Delphi consensus criteria.) citeturn9search1turn9search5  
3) **Clustering** on coded features (binary/ordinal) to test whether axes are redundant or collapse to fewer latent factors (optional, reported as robustness check). citeturn1search3

### E‑A2T and the L0–L5 mapping

E‑A2T scores a system as a vector:

**E‑A2T = ⟨C, A, O, T, R, G⟩**

- **C (Capability):** planning/tool use/long-horizon task execution.  
- **A (Authority/Authorization):** what the system is allowed to do (write/execute/irreversible actions) and how access is controlled.  
- **O (Oversight/Sign-off):** human approvals, veto/rollback, and “stop-and-ask” mechanisms.  
- **T (Traceability/Auditability):** structured logs, provenance, and evidence-chain completeness.  
- **R (Risk/Blast Radius):** potential harm and irreversibility under plausible misuse or failure, including security threats.  
- **G (Governance/Org Form):** organizational embedding: who owns decisions, monitoring, incident response.

This explicitly separates “capability” from “permission,” consistent with governance work emphasizing lifecycle roles and accountability separation. citeturn1search1turn2search0turn12search0

We then define an **L0–L5 scalar** rating for communication and certification, inspired by L0–L5 driving automation (from “no automation” to “full automation”) and adapted to enterprise AI “business-state automation.” citeturn3search25turn3search18turn3search2

### Validation plan and statistics

We specify two validation paths.

**Path A: Delphi + expert agreement.** Delphi reporting conforms to systematic guidance on defining consensus (common threshold ≈ 75% agreement; final threshold chosen a priori). citeturn9search1turn9search5

**Path B: Multi-rater grading of public-evidence system instances.** Inter-rater agreement computed via:

- **Cohen’s κ** for two raters. citeturn9search6  
- **Fleiss’ κ** for ≥3 raters. citeturn9search11  
- **Weighted κ** when treating levels as ordinal (recommended for axis levels). citeturn9search6turn9search30  

## Results

### E‑A2T axis definitions and measurable indicators

The table below operationalizes each axis in a manner intended to be implementable as (a) an assessment questionnaire and (b) an automated checker over orchestration code + IAM/policy + logging schemas, following the “code inspection” philosophy for autonomy measurement. citeturn1search3turn2search3

| Axis | What it measures | Observable indicators (examples) | Measurement mode |
|---|---|---|---|
| C Capability | Task decomposition + tool use + persistence | tool-calling loop; multi-step planning; memory; retry/repair; stop conditions; long-horizon behavior | runtime traces; orchestration code; product docs citeturn10search1turn1search2 |
| A Authority/Authorization | Permission to change state | write/delete/execute; external side effects; least privilege; tool allowlists; action-group limits | IAM policy graphs; allowlists; action specs citeturn4search1turn4search9 |
| O Oversight/Sign-off | Human gating & intervention | approval required for sensitive tools; veto/rollback; interrupts; escalation policies | workflow config; HITL middleware; approval logs citeturn8search10turn8search34 |
| T Traceability/Auditability | Evidence chain completeness | structured logs; provenance model; request IDs; immutable storage; retention windows | log schema + access controls; PROV mapping citeturn2search3turn2search1 |
| R Risk/Blast Radius | Potential impact of failure/misuse | irreversibility; financial/security exposure; prompt injection susceptibility; data exfil channels | threat modeling; tool categorization; benchmarks citeturn12search6turn12search1turn2search0 |
| G Governance/Org Form | Organizational embedding & accountability | named accountable owner; post-deploy monitoring; incident response; recertification | governance docs; ISO-style management system controls citeturn2search2turn3search1turn2search0 |

### L0–L5 rating definitions and mapping rules

**Driving automation inspiration.** SAE J3016 communicates a six-level continuum from Level 0 (no automation) to Level 5 (full automation), widely summarized for the public and used by organizations including AAA. citeturn3search25turn3search18turn3search2  
**Enterprise AI adaptation.** We map “dynamic driving task” → “business-state task,” and “driver responsibility transfer” → “organizational responsibility transfer.”

| L-level | Short name | Minimum E‑A2T gating rules (sufficient conditions) | Typical HCI posture |
|---|---|---|---|
| L0 | Read-only interaction & retrieval | A=0 (no production write); O≤1; T optional; R low | “Assistant as reference”; user fully responsible |
| L1 | Static workflow automation | C≥1, A≤2; deterministic steps; O human monitors exceptions; T basic | “Automation as macro”; user supervises execution |
| L2 | Dynamic tool use with local autonomy | C≥3; tool calling; A≤3 (bounded); O≥2 via interrupts/approval on sensitive actions | “Co-pilot”; frequent human intervention in loop citeturn10search1turn8search34 |
| L3 | Supervised production agent | A≥3 (production write exists); O≥3 (mandatory sign-off for high-risk actions); T≥3 (structured audit trail) | “Human sign-off”; controlled autonomy in bounded domain citeturn2search1turn1search1 |
| L4 | Governed enterprise agentic system | C≥4; A=4 (bounded by ODD-like guardrails); O≥3; T≥4; formal risk ops | “Unattended within fences”; human override + post-market monitoring citeturn2search0turn1search2 |
| L5 | Unbounded autonomous enterprise | A=5; O minimal by default; T≥4; governance implies machine-driven goal selection | Mostly conceptual; extreme accountability challenges citeturn12search0turn2search0 |

### Pilot inventory and scoring of publicly evaluable systems

**Scope and limitation.** For closed commercial systems, we cannot access internal telemetry or private security posture; thus we score based on **public evidence**: official documentation, product docs, security/governance pages, release notes, API specs, and (where relevant) reputable reporting. This matches the “code inspection / evidence-based” philosophy for autonomy assessment (but with reduced confidence). citeturn1search3turn4search2turn6search20

**Scoring convention.** Each axis uses a 0–5 ordinal scale; we report a **nominal score** (typical documented configuration) plus a short evidence pointer. R (risk) here denotes *potential blast radius under plausible deployment*, not “system is unsafe.” Threat catalogs and benchmarks motivate conservative R assignments when tool access and external actions are supported. citeturn12search1turn12search6

#### System inventory table

| System | Type | Evidence basis | Nominal E‑A2T (C,A,O,T,R,G) | L-level |
|---|---|---|---|---|
| OpenAI Responses API | Commercial API | built-in tools (web/file search, computer use); agent-like interface citeturn4search3turn4search0turn4search8 | (3,2,2,2,3,1) | L2 |
| AWS Agents for Amazon Bedrock | Commercial platform | orchestration with action groups + knowledge bases; agent predicts API operations citeturn4search1turn4search4turn4search11 | (3,3,2,2,4,2) | L2–L3 (config) |
| Google Vertex AI Agent Builder | Commercial platform | tool governance via Cloud API Registry; agent development frameworks citeturn4search9turn4search28turn4search7 | (3,3,2,2,4,2) | L2–L3 (config) |
| Microsoft Copilot Studio | Commercial platform | agent-building docs + governance emphasis; agent adoption capabilities citeturn4search2turn4search21turn4search13 | (3,3,2,2,4,3) | L2–L3 (config) |
| Snowflake Cortex Agents | Commercial data platform | agents plan tasks and use tools; usage history view provides visibility citeturn6search12turn6search6turn6search20 | (3,3,2,3,4,3) | L2–L3 (config) |
| Databricks Mosaic AI Agent Framework | Commercial platform | create agents; deploy/monitor; governance framework published citeturn6search5turn6search13turn6search23 | (3,3,2,3,4,3) | L2–L3 (config) |
| SAP Joule Studio | Commercial enterprise suite | build/manage Joule agents; orchestration across SAP/non-SAP citeturn6search15turn6search34turn6search36 | (3,4,2,2,4,3) | L2–L3 (config) |
| ServiceNow Now Assist AI agents | Commercial enterprise workflow | release notes describe agents that “perceive, decide, proactively act” citeturn5search1turn5search33 | (3,4,2,2,5,3) | L2–L3 (config) |
| Salesforce Agentforce | Commercial enterprise suite | setup + allowlist/security controls referenced in help docs citeturn5search4turn5search24turn5search28 | (3,4,2,2,5,3) | L2–L3 (config) |
| IBM watsonx Orchestrate | Commercial enterprise orchestration | auditing logs guidance; approvals/workflows mentioned citeturn5search2turn5search10turn5search26 | (3,3,2,4,4,3) | L2–L3 (config) |
| UiPath Agents (Automation Cloud) | Commercial automation platform | governance via policies; audit logs and prompt saving controls citeturn5search27turn5search15turn5search19 | (3,4,3,4,4,4) | L3 |
| Automation Anywhere (Automation 360) | Commercial automation platform | audit logs for GenAI fallback events in bots citeturn5search39 | (2,3,2,3,4,3) | L2–L3 |
| LangChain | Open-source framework | agents + tools; HITL middleware for tool approvals citeturn6search10turn6search3turn8search10 | (3,2,3,2,4,1) | L2 |
| LangGraph | Open-source framework | interrupts and persistence enable HITL + recovery patterns citeturn8search34turn8search19 | (3,2,3,2,4,1) | L2 |
| LlamaIndex | Open-source framework | agentic systems, tools, memory; tool abstractions citeturn7search9turn7search1turn7search5 | (3,2,2,2,4,1) | L2 |
| Microsoft AutoGen | Open-source framework | multi-agent workflows; HITL workflows in docs citeturn7search0turn7search23turn1search3 | (3,2,2,2,4,1) | L2 |
| Microsoft Agent Framework | Open-source framework | workflows w/ checkpointing + HITL support; tool/MCP integration citeturn7search20turn7search35 | (3,2,3,2,4,1) | L2 |
| CrewAI | Open-source framework | “guardrails, memory, knowledge, observability” positioning citeturn7search2turn7search13 | (3,2,2,2,4,1) | L2 |
| Haystack Agents | Open-source framework | tool-calling agent component; exit conditions citeturn8search32turn8search4turn8search1 | (3,2,2,2,4,1) | L2 |
| Dify | Open-source platform | agentic workflows platform; agent node supports autonomous reasoning in workflows citeturn8search2turn8search37turn8search8 | (3,3,2,3,4,2) | L2–L3 (config) |
| OpenHands | Open-source platform | sandboxed runtime + access control + auditability claims in official site citeturn7search3turn7search14 | (4,3,2,2,4,2) | L2–L3 (config) |
| AutoGPT | Open-source project | autonomous agent project framing; security policy present citeturn8search0 | (3,2,1,1,4,1) | L2 |
| AgentGPT | Open-source project | goal decomposition + execution loop in README citeturn8search30 | (3,2,1,1,4,1) | L2 |

**Interpretation (pilot).** The public ecosystem clusters heavily in **L2–L3 configurable territory**: tool execution is well supported, but production-grade sign-off gates and certifiable auditability are uneven and usually depend on deployment configuration rather than the framework itself. This is consistent with empirical observations that autonomy is shaped by product and user practices, and with code-inspection work that emphasizes orchestration/oversight structure rather than raw model power. citeturn1search2turn1search3

### Risk matrix and governance implications

We recommend treating autonomy as **risk-bounded**: higher A (authority) without matching O (oversight) and T (traceability) produces unacceptable governance exposure under both security threat models (prompt injection) and regulatory record-keeping expectations for high-risk systems. citeturn12search1turn12search6turn2search1

**Risk matrix (illustrative).**

| | Low Authority (A0–A1) | Medium Authority (A2–A3) | High Authority (A4–A5) |
|---|---|---|---|
| Low Risk domain (R0–R1) | OK with minimal T | Require baseline T + monitoring | Require O gating on sensitive actions |
| Medium Risk domain (R2–R3) | Add structured logs (T≥2) | O≥2 + tool allowlists + T≥3 | O≥3 + rollback + T≥4 |
| High Risk domain (R4–R5) | Rarely justified | Only with strong O+T and dedicated governance | Only with certification + continuous monitoring |

This aligns with the EU AI Act emphasis on logging and traceability for high-risk systems and with NIST AI RMF’s lifecycle risk management framing. citeturn2search1turn2search0

### Mermaid diagrams for taxonomy and validation workflow

**E‑A2T and certification relationship.**

```mermaid
flowchart LR
  A[Enterprise AI System] --> C[Capability C]
  A --> AU[Authority/Authorization A]
  A --> O[Oversight/Sign-off O]
  A --> T[Traceability/Auditability T]
  A --> R[Risk/Blast Radius R]
  A --> G[Governance/Org Form G]
  C & AU & O & T & R & G --> S[L0-L5 rating]
  S --> Cert[AI System Automation Certificate]
```

**Validation workflow (two-path).**

```mermaid
flowchart TD
  P[Define rubric + evidence requirements] --> D[Delphi: refine axes + thresholds]
  P --> E[Public-evidence grading: 20-50 systems]
  D --> K[Compute agreement stats]
  E --> K
  K --> R[Revise rubric + publish v1]
```

## Discussion

### Why E‑A2T must be multi-dimensional

Single-axis “autonomy levels” are valuable for communication but can be misleading in enterprise settings because they collapse distinct, independently variable properties:

- A system can be **high capability** yet **low authority** (e.g., strong tool planning but no production write). citeturn4search3turn4search8  
- A system can be **high authority** yet **low auditability**, creating “accountability gaps” that internal audit frameworks warn against. citeturn10search3turn2search1  
- A system can appear “autonomous” while actually being **human-mediated** in the tail, consistent with evidence that autonomy is co-constructed and concentrated in long-tail sessions. citeturn1search2

E‑A2T addresses this by requiring the rating to express **capability, permissions, oversight, and traceability together**, and by treating the scalar L0–L5 label as a **derived, certifiable summary** rather than the measurement itself.

### HCI implications: Oversight is not just “more approval”

Classic human–automation research shows that over-automation can degrade vigilance and situation awareness; effective oversight requires interaction designs that keep humans calibrated and able to intervene. citeturn0search6turn12search3 In enterprise agentic systems, approval UX must avoid becoming “rubber stamp” while still keeping throughput viable. This implies:

- Policy-driven “interrupts” or HITL middleware for sensitive actions, rather than end-to-end manual control. citeturn8search34turn8search10  
- Interfaces that expose *what the agent is about to do and why*, informed by human-AI interaction guidelines (e.g., set expectations, expose uncertainty, support efficient correction). citeturn12search3

### Certification proposal: AI System Automation Certificate

We propose an “AI System Automation Certificate” (ASAC) as a practical bridge between taxonomy and operational governance, inspired by proposals for autonomy certificates and grounded in risk-management standards. citeturn1search0turn2search0turn3search1

**Assessment workflow (summary).**
1) **Scope definition:** system boundary, deployment context, affected stakeholders, ODD-like constraints (business “geofencing”). citeturn2search0  
2) **Evidence package:**  
   - Tool inventory + allowlists/action specs (Authority) citeturn4search1turn4search9  
   - Oversight policy (what requires sign-off; how veto/rollback works) citeturn8search10turn8search34  
   - Audit log schema and retention (Traceability), ideally provenance-compatible citeturn2search3turn2search1  
   - Threat model / security test plan referencing common LLM risk catalogs citeturn12search1turn12search6  
3) **Scoring:** E‑A2T axis scores + L0–L5 mapping; identify required mitigations to reach target L-level.  
4) **Decision:** certificate issuance, conditions, expiry.  
5) **Recertification:** on major model changes, tool changes, permission scope expansions, or at least annually; aligned with AI management system expectations for continual improvement. citeturn2search2turn3search1

**Compliance mapping.**
- **NIST AI RMF:** ASAC artifacts map naturally onto Govern/Map/Measure/Manage functions. citeturn2search0  
- **EU AI Act record‑keeping:** T-axis requirements can be aligned with mandatory logging for high-risk systems. citeturn2search1turn3search4  
- **ISO/IEC 42001 and 23894:** the certificate process can be packaged as an operational control within an AI management system and risk-management guidance. citeturn2search2turn3search1

### Threats to validity and limitations

- **Public-evidence bias:** product documentation may omit constraints, failure modes, or internal safety controls; scoring confidence varies by vendor disclosure. citeturn1search3  
- **Configurability:** most frameworks can be deployed from “safe sandbox” to “high authority” depending on IAM; therefore L-level should be treated as a property of the **deployed system**, not the framework name. citeturn1search1turn4search1  
- **Search count incompleteness:** restricted database access can prevent automatic counting; counts must be finalized by manual export at submission time. citeturn11search0turn0search0

## Conclusion, Acknowledgments, References, and Appendices

### Conclusion

This draft delivers a CHI-style, reproducible blueprint for enterprise AI autonomy rating and certification:

- A multi-dimensional taxonomy (E‑A2T) that integrates autonomy with governance essentials (authorization, sign-off, auditability, blast radius). citeturn1search1turn2search0turn2search1  
- A communicable L0–L5 maturity label inspired by driving automation’s responsibility-transfer logic. citeturn3search25turn3search18  
- A certification approach that bridges HCI oversight design and operational governance aligned with recognized frameworks and standards. citeturn2search0turn2search2turn3search1

In CHI terms, the paper positions autonomy not as a “capability brag,” but as an HCI+governance design space where **interaction, policy, and audit infrastructure** determine whether autonomy is safe and useful.

### Acknowledgments

To be completed for submission (funding, institutional support, expert participants, and artifact reviewers).

### References (copyable list with links)

> Formatting note: This is a draft reference list oriented toward ACM/CHI submissions; authors should finalize formatting according to the CHI template at submission time. (URLs included because the author request explicitly asked for complete links.)

- Amershi, S., Weld, D., Vorvoreanu, M., et al. (2019). *Guidelines for Human-AI Interaction*. CHI ’19. https://doi.org/10.1145/3290605.3300233 citeturn12search3  
- Chan, A., Salganik, R., Markelius, A., et al. (2023). *Harms from Increasingly Agentic Algorithmic Systems*. arXiv:2302.10329. https://arxiv.org/abs/2302.10329 citeturn12search0  
- Cihon, P., Stein, M., Bansal, G., Manning, S., & Xu, K. (2025). *Measuring AI agent autonomy: Towards a scalable approach with code inspection*. arXiv:2502.15212. https://arxiv.org/abs/2502.15212 citeturn1search3  
- Diamond, I. R., Grant, R. C., Feldman, B. M., et al. (2014). *Defining consensus: A systematic review recommends methodologic criteria for reporting of Delphi studies*. *J Clin Epidemiol*, 67(4), 401–409. https://doi.org/10.1016/j.jclinepi.2013.12.002 citeturn9search1  
- Endsley, M. R. (2017). *From Here to Autonomy: Lessons Learned from Human–Automation Research*. *Human Factors*, 59(1), 5–27. https://doi.org/10.1177/0018720816681350 citeturn0search6  
- Feng, K. J. K., McDonald, D. W., & Zhang, A. X. (2025). *Levels of Autonomy for AI Agents*. arXiv:2506.12469. https://arxiv.org/abs/2506.12469 citeturn1search0  
- Fleiss, J. L. (1971). *Measuring nominal scale agreement among many raters*. *Psychological Bulletin*, 76(5), 378–382. https://doi.org/10.1037/h0031619 citeturn9search11  
- Lewis, P., Perez, E., Piktus, A., et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. arXiv:2005.11401. https://arxiv.org/abs/2005.11401 citeturn10search0  
- Mitchell, M., Wu, S., Zaldivar, A., et al. (2018/2019). *Model Cards for Model Reporting*. arXiv:1810.03993. https://arxiv.org/abs/1810.03993 citeturn10search2  
- National Institute of Standards and Technology. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1*. https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf citeturn2search0  
- OpenAI. (2023). *Practices for Governing Agentic AI Systems*. https://cdn.openai.com/papers/practices-for-governing-agentic-ai-systems.pdf citeturn1search1  
- OWASP. (n.d.). *OWASP Top 10 for Large Language Model Applications*. https://owasp.org/www-project-top-10-for-large-language-model-applications/ citeturn12search1  
- Page, M. J., McKenzie, J. E., Bossuyt, P. M., et al. (2021). *The PRISMA 2020 statement: an updated guideline for reporting systematic reviews*. *BMJ*, 372, n71. https://www.bmj.com/content/372/bmj.n71 citeturn0search0  
- Parasuraman, R., Sheridan, T. B., & Wickens, C. D. (2000). *A model for types and levels of human interaction with automation*. *IEEE TSMC-A*, 30(3), 286–297. https://doi.org/10.1109/3468.844354 citeturn0search12  
- Shavit, Y., Agarwal, S., et al. (2023). *Practices for Governing Agentic AI Systems* (web landing). https://openai.com/index/practices-for-governing-agentic-ai-systems/ citeturn1search5  
- W3C. (2013). *PROV-DM: The PROV Data Model*. https://www.w3.org/TR/prov-dm/ citeturn2search3  
- Zhan, Q., Liang, Z., Ying, Z., & Kang, D. (2024). *InjecAgent: Benchmarking Indirect Prompt Injections in Tool-Integrated Large Language Model Agents*. arXiv:2403.02691. https://arxiv.org/abs/2403.02691 citeturn12search6  
- SAE International. (2021). *SAE J3016 Levels of Driving Automation* (PDF mirror). https://wiki.unece.org/download/attachments/128418539/SAE%20J3016_202104.pdf?api=v2 citeturn3search25  
- American Automobile Association. (2020). *Evaluating Active Driving Assistance Systems* (fact sheet PDF). https://newsroom.aaa.com/wp-content/uploads/2020/11/Evaulating-ADA-Fact-Sheet-FINAL-7-30-20.pdf citeturn3search18  
- EU AI Act (public explainer page for Article 12 record-keeping). https://data.europa.eu/eli/reg/2024/1689/oj (access path) and summary page: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-12 citeturn3search4turn2search1  
- ISO/IEC 42001:2023. https://www.iso.org/standard/42001 citeturn2search2  
- ISO/IEC 23894:2023. https://www.iso.org/standard/77304.html citeturn3search1

(Commercial/open-source documentation sources used for the pilot inventory are cited inline in the system table.)

### Appendices (templates and copyable artifacts)

**Appendix A: Copyable search strings (S1–S6)**  
Use the following conceptual strings; adjust syntax to each database (ACM DL “Abstract/Title/Keyword” controls; IEEE Xplore “Metadata Only”; Scopus/WOS field tags).

```text
S1 (Core autonomy levels):
("levels of automation" OR "levels of autonomy" OR "adjustable autonomy" OR "autonomy levels")
AND (agent* OR "agentic system*" OR "intelligent agent*" OR "LLM agent*")

S2 (HITL / oversight):
("human-in-the-loop" OR HITL OR oversight OR approval OR "human oversight" OR "sign-off" OR "human approval")
AND (agent* OR automation OR "tool use" OR "tool-using")

S3 (Governance + auditability):
(governance OR auditability OR traceability OR provenance OR "audit log*" OR "record-keeping")
AND (enterprise OR "production" OR deployment OR "workflow automation")

S4 (Enterprise maturity / rating):
(maturity OR "maturity model" OR rating OR certification OR "automation rating")
AND (enterprise OR organization OR "business process")

S5 (Agent security / prompt injection):
("prompt injection" OR "indirect prompt injection" OR "tool-integrated" OR "excessive agency")
AND (agent* OR autonomy OR tool*)

S6 (Standards/regulation alignment):
("AI risk management" OR "AI management system" OR "risk framework")
AND (NIST OR "AI RMF" OR ISO OR "EU AI Act" OR "record-keeping")
```

**Appendix B: Coding sheet CSV template**

```csv
paper_id,authors,year,title,venue_or_source,doc_type,empirical_type,domain,automation_levels_present,dimensions_covered,governance_mechanisms,evaluation_metrics,key_findings,notes,url
P001,,,,,,,,,,,,,,
```

Field guidance:
- `doc_type`: framework / empirical study / benchmark / standard / regulation / product doc  
- `empirical_type`: user study / experiment / case study / log analysis / none  
- `dimensions_covered`: C;A;O;T;R;G (multi-select)  
- `evaluation_metrics`: success rate; error types; κ; audit completeness; etc. citeturn9search6turn9search11  

**Appendix C: Expert questionnaire (E‑A2T scoring)**  
(Each item requires evidence links: logs, configs, docs, code, screenshots.)

```text
C: Capability
- Does the system execute multi-step plans via tool-calling loops?
- Does it persist memory or state across steps/sessions?
- Does it implement retry/repair and explicit stop conditions?

A: Authority/Authorization
- What write/execute/delete capabilities exist?
- Are there allowlists, action schemas, least-privilege IAM constraints?

O: Oversight/Sign-off
- Which actions require explicit human approval?
- Can humans veto and trigger rollback?
- Are there interrupt/stop-and-ask patterns?

T: Traceability/Auditability
- Are tool calls and outcomes logged with request IDs and timestamps?
- Is there structured provenance (inputs, model/version, actions, outputs)?
- Log retention and integrity controls?

R: Risk/Blast Radius
- Are actions irreversible? Do they affect money, security, external comms?
- Known injection/exfiltration threat model coverage?

G: Governance/Org Form
- Named accountable owner? incident response plan? recertification triggers?
- Alignment to risk framework / management-system controls?
```

**Appendix D: System scoring template (public-evidence grading)**

```text
System instance ID:
System name/version:
Evidence URLs (docs, release notes, code, security whitepapers):
Deployment assumption (public-only / typical enterprise config / sandboxed):

Scores: C __ / A __ / O __ / T __ / R __ / G __
Computed L0–L5:
Confidence (low/medium/high) + rationale:
Key gaps to reach target L-level:
```

**Appendix E: AI System Automation Certificate form (ASAC)**

```text
Certificate ID:
Applicant organization:
System name + scope boundary:
Target certified L-level:
E‑A2T vector:
Evidence package checklist:
- Tool inventory + allowlists
- IAM / authorization mapping
- Oversight policy + sign-off workflow
- Audit log schema + retention/integrity controls
- Threat model + security testing evidence
- Incident response + monitoring plan
- Recertification triggers

Decision:
- Pass / Conditional pass / Fail
Conditions & expiry date:
Auditor name/team:
```

**Chinese-readable supplemental sources (optional citations for localized compliance context).**  
- A Chinese-language overview of NIST AI RMF and its positioning as non-binding guidance (Taiwan legal/industry commentary). citeturn2search8turn2search4  
- A Chinese-language briefing on EU AI Act risk tiers and implementation guidance (Taiwan legal/industry commentary). citeturn3search11