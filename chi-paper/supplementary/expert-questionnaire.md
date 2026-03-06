# Coding Prompt Template

## Capability
- Does the system execute multi-step plans via tool-calling loops?
- Does it persist memory or state across steps or sessions?
- Does it implement retry or repair behavior and explicit stop conditions?

## Authority
- What write, execute, or delete capabilities exist?
- Are there allowlists, action schemas, or least-privilege IAM constraints?

## Watch
- Which actions require explicit human approval?
- Can humans veto and trigger rollback?
- Are there interrupt or stop-and-ask patterns?

## Trace
- Are tool calls and outcomes logged with request IDs and timestamps?
- Is there structured provenance for inputs, model version, actions, and outputs?
- What log-retention and integrity controls exist?

## Spillover
- Are actions irreversible?
- Do they affect money, security, external communications, or high-risk records?
- Is there known injection or exfiltration threat-model coverage?

## Governance
- Is there a named accountable owner?
- Is there an incident-response plan?
- Are there recertification triggers?
- Is there alignment to a risk framework or management-system control set?
