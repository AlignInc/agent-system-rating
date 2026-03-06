# Autonomy Compass Codebook and Taxonomy Schema

This supplementary codebook provides the pre-level taxonomy, operational anchors for the 0--5 Compass scales, domain-risk anchors, and short worked examples.

## Taxonomy and Levelability Schema

### Artifact Class
- `A1`: end-user application
- `A2`: delegated workflow product
- `A3`: orchestration framework / SDK
- `A4`: builder / studio
- `A5`: runtime / tool / protocol infrastructure
- `A6`: governance / HITL / observability tooling
- `A7`: asset repository
- `A8`: evaluation / benchmark / dataset artifact
- `A9`: tutorial / demo
- `A10`: enterprise platform

### Surface Subtype (closed products only)
- `S0`: chat / information copilot
- `S1`: search surface
- `S2`: coding surface
- `S3`: model / API surface
- `S4`: workflow automation surface
- `S5`: agent builder
- `S6`: enterprise platform
- `S7`: boundary probe

### Deployment Proximity
- `D0`: non-deployable asset
- `D1`: upstream enabler
- `D2`: bounded executable surface
- `D3`: operational deployment surface

### Evidence Sufficiency
- `E0`: minimal public evidence
- `E1`: partial public evidence
- `E2`: adequate public evidence for watch / fallback / trace / governance coding
- `E3`: strong public evidence for watch / fallback / trace / governance coding

### Nominal Autonomy
- `NA`: not levelable
- `L0-L5`: responsibility-transfer level

In the full schema, nominal levels are assigned only to `D2/D3` items with `E2/E3` evidence. All other items remain `NA` and should not be forced into a nominal ladder slot.

### Governance Status
- `Pass`
- `Conditional pass`
- `Fail`
- `Unrated`

Governance status can be recorded for any item, but `D0/D1` items will usually remain `Unrated` because they are upstream artifacts rather than directly deployable systems.

## Frozen Release Proxy
- The public CSV release serializes only coarse object tags (`application` / `framework`) for open-source items.
- In that frozen release, frameworks are held in a coarse `NL` bucket for nominal ladder purposes.
- Open-source applications retain provisional `L0-L2` readings under a conservative public-evidence interpretation.
- The full `A/S/D/E` schema above is the stricter analytic taxonomy used by the paper.

## Capability
- `0`: no meaningful multi-step execution evidence
- `1`: retrieval, drafting, or simple scripted assistance
- `2`: bounded multi-step execution or deterministic orchestration
- `3`: dynamic tool choice and goal-directed local execution
- `4`: strong multi-step planning with repair or retry behavior across a bounded operating flow
- `5`: robust cross-domain operating competence with sustained execution across heterogeneous systems

## Authority
- `0`: no public evidence of external write or actuation power
- `1`: narrow or reversible write actions under tight human setup
- `2`: bounded write or execution authority across one tool or one local environment
- `3`: meaningful authority across multiple tools or stateful environments
- `4`: broad authority over consequential systems, records, or communications
- `5`: organization-scale or cross-domain authority with major real-world consequence potential

## Watch
- `0`: no documented supervision or interrupt surface
- `1`: coarse human awareness or informal supervision only
- `2`: ad hoc approval or stop points for selected actions
- `3`: explicit review or sign-off at consequential boundaries
- `4`: structured human or system watch with escalation and rollback hooks
- `5`: continuous and independently reviewable monitoring with formal anomaly handling

## Trace
- `0`: no persistent action log
- `1`: coarse textual record only
- `2`: action log without stable IDs or provenance chain
- `3`: structured log with timestamps and action metadata
- `4`: provenance-linked log with retention policy and integrity controls
- `5`: independently reviewable provenance and tamper-evident retention

## Spillover
- `0`: negligible external consequence
- `1`: reversible local side effects
- `2`: meaningful but bounded local impact
- `3`: moderate financial, security, or communication spillover
- `4`: high-consequence spillover affecting multiple users, systems, or records
- `5`: severe or society-facing spillover including safety, rights, or critical-system harm

## Governance
- `0`: no public evidence of ownership or governance process
- `1`: minimal or implicit ownership signals
- `2`: partial documentation of review, escalation, or security policy
- `3`: named ownership plus documented review or incident processes
- `4`: formal governance integration with review cycles and recertification triggers
- `5`: durable institution-level governance with independently inspectable assurance structures

## Domain-Risk Anchors
- `R0-R1`: internal, reversible, low-spillover actions.
- `R2-R3`: external communication, moderate economic exposure, or moderate security exposure.
- `R4-R5`: money movement, rights-affecting public-sector action, critical infrastructure, or other high-consequence state change.

## Worked Examples

### Example A: Typical L2 application
- Object type: end-user application
- Public reading: dynamic tool use in a bounded task frame
- Leveling decision: `L2`
- Compass sketch: capability `3`, authority `1-2`, watch `0-1`, trace `0-1`, spillover `1-2`, governance `0-1`
- Why not L3: execution remains local-task-bounded and still presumes continuous human steering or verification

### Example B: Near-L3 but failed threshold
- Object type: organizational platform or boundary probe
- Public reading: broad actuation or orchestration surface
- Leveling decision: `near-L3 candidate`, not certified
- Failure reason: no public evidence of system-owned watch plus no explicit safe-hold fallback
- Certification reading: `conditional pass` or `fail`, depending on trace and governance

### Example C: High-authority, low-governance open-source case
- Object type: upstream open-source artifact
- Public reading: strong tool integration with consequential local actions
- Leveling decision: often still `L2`
- Compass sketch: authority elevated relative to corpus, trace thin, governance thin
- Interpretation: supply-chain raw material rather than accountable deployed system
