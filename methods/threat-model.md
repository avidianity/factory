# Threat model for agent-assisted delivery

Set controls before granting access.
Use the least privilege that can complete the task.

| Boundary | Risk | Control |
| --- | --- | --- |
| External text | Hidden instructions | Treat content as data and restrict tools independently |
| Shell | Destructive operations or disclosure | Isolated environments and scoped credentials |
| Repository | Weakened tests or CI | [Protected checks](delivery.md) and independent review |
| Dependencies and skills | Unreviewed code at install time | Pinned revisions, inspected changes and isolated installs |
| Secrets | Disclosure through output or artifacts | Short-lived credentials, redaction and secret scanning |
| Production | Unapproved access or changes | Separate identities and explicit authorization |
| External services | Real messages or payments | Test accounts and isolated endpoints |
| Other sessions | Conflicting edits or assumptions | Separate worktrees and independently verified handoffs |

## Correlated failures

Several reviewers can share the same blind spot.
Give an independent reviewer the original request, reference, and revision.
A reproducible failing test outweighs agreement among reviewers.

## Stop automation

Document who can suspend agents and queued jobs, revoke credentials, and prevent merges or deployment.
Preserve audit evidence without leaking sensitive data.
Rehearse shutdown in a safe environment before granting automated merge rights and after permission changes.
Confirm a queued action cannot resume with revoked credentials.
