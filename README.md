# SOC operations lab

Windows event collection, Splunk investigations and the evidence behind each decision.

**22 December 2026** · Windows 11 Pro · Sysmon 4.91 schema · Splunk Enterprise 10.2.9 · Universal Forwarder 10.2.11

A search that returned zero events led to two separate checks. Could Splunk still search historical data after a license restriction? Could Windows supply a reliable new stream? The first check recovered **4,962,120 searchable events**. The second surfaced **two driver queue loss reports** during startup. I kept the forwarder stopped while preparing a verified TLS connection.

[Read the December investigation](docs/engineering-checkpoints/2026-12-22/README.md) · [Explore the lab](00-infrastructure/README.md) · [See the evidence](docs/engineering-checkpoints/2026-12-22/evidence/README.md)

## What the evidence supports

| Question | Finding | Reproduce or inspect |
|---|---|---|
| Did search recover? | Yes. Two historical indexes returned data. Both December warning summaries show zero. | [SPL and time ranges](docs/engineering-checkpoints/2026-12-22/search.md) |
| Is the endpoint generating events? | Yes. Eleven event IDs across 17,488 retained records. Four error events qualify the result. | [Boot timeline and workload](docs/engineering-checkpoints/2026-12-22/endpoint.md) |
| Does a remote thread mean compromise? | Two earlier examples traced to scheduled processes. That conclusion applies only to those two. | [Process investigation](docs/field-notes/endpoint-triage.md) |
| Is Windows data reaching the new index? | Unproven. The dedicated index was empty. The receiver still used plain Splunk TCP. | [Certificate staging](docs/engineering-checkpoints/2026-12-22/forwarding.md) |

## Lab at the checkpoint

```mermaid
flowchart TD
    A["Analyst workstation"] -->|"SSH tunnel"| B["Splunk Web"]
    B --> C["Historical search"]
    C --> D["main"]
    C --> E["BOTSv3"]
    F["Windows Sysmon"] --> G["Local operational channel"]
    G -. "Access test pending" .-> H["Forwarder stopped"]
    H -. "TLS cutover pending" .-> I["Splunk receiver"]
    I -. "Delivery unverified" .-> J["win_sysmon · 0 events"]
```

Solid lines show paths observed in the lab. Dotted lines mark the proposed pilot. The historical indexes belong to earlier activity.

## Follow the work

1. [November baseline](docs/field-notes/platform.md) covers the network repair, backup, upgrade and hardening.
2. [Telemetry validation](docs/field-notes/endpoint-triage.md) documents benign tests, process correlation and remaining coverage gaps.
3. [Checkpoint history](docs/engineering-checkpoints/README.md) separates each dated observation from the current state.
4. [Earlier investigations](case-studies/README.md) revisit three detection exercises, BOTSv3 and two packet analysis cases.
5. [Next acceptance test](00-infrastructure/runbooks/pilot.md) defines how to prove or reject encrypted delivery of one new event.

## Verify the published evidence

Run `python tools/verify.py` from the repository root with Python 3.9 or later. The offline check uses only the standard library. It verifies the evidence hashes, arithmetic, reference XML structure and local document links. It makes no lab connections.

This is a personal training environment. The [evidence guide](docs/standards/README.md) explains how the figures and screenshots were selected. The [roadmap](project-management/ROADMAP.md) distinguishes completed investigations from future work. [Change history](CHANGELOG.md) records the milestones.
