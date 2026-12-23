# What comes next

[Portfolio](../README.md) · [Pilot checks](../00-infrastructure/runbooks/pilot.md)

| Priority | State on 22 December | Exit evidence |
|---|---|---|
| Network and search baseline | VERIFIED within the tests shown | Historical ordinary-index counts, internal warning summaries and reachability matrix |
| Endpoint telemetry | IN_PROGRESS | Repeat the reboot observation, compare available records, resolve or bound event loss and reconcile the live XML |
| Windows forwarding | IN_PROGRESS | Verified TLS, negative identity test, minimal channel permissions, unique event match, restart and licensed usage review |
| Recovery readiness | PLANNED | Independent backup and a documented restore with integrity checks |
| SOC L1 and L2 | PLANNED for the rebuilt lab | Fresh alert, triage record, scope, escalation decision and closure against a known result |
| Detection engineering | PLANNED | Versioned query, field prerequisites, control cases and a documented failure mode |

Further work includes hunting, intelligence enrichment, incident response and forensics. Automation, analyst assistance and an integrated validation exercise follow only when the inputs can be trusted. The lab uses existing hardware and free tools.
