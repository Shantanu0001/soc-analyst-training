# 22 December 2026 · Resuming Windows telemetry

[Home](../../README.md) · [What happened next](../../investigations/15-forwarder-startup-failure.md)

**Decision on 22 December** · Continue with receiver validation. Keep the forwarder stopped until the identity, transport and channel tests pass.

The November record ended with an email setting verified and normal searches still in doubt. This investigation covered the late 9 November checks and the December session through conversion of the public CA certificate on Windows. The observations come from operator console output and screenshots. No live change is performed by this documentation.

| Step | What changed | Status on 22 December |
|---|---|---|
| [1 · Restore confidence in search](search.md) | Active warnings reached zero. A wider time range recovered both historical indexes. | VERIFIED for the queries shown |
| [2 · Assess endpoint quality](endpoint.md) | A local workload sample revealed two queue reports and two configuration errors near reboot. | VERIFIED for retained records. Cause open |
| [3 · Prepare transport](forwarding.md) | Created a destination, validated the installer, staged a receiver certificate and encoded the public CA on Windows. | IMPLEMENTED. File checks passed through DER transfer |
| [4 · Prove delivery](../../lab/runbooks/sysmon-forwarding.md) | Validate the trust path, effective permissions and a uniquely marked event. | PLANNED |

## The observation that changed the plan

The final hour of local XML projected to 226.497 MiB per day if repeated. File creation and registry changes accounted for 6,963 of 8,339 events in that hour. A single busy hour gives weak evidence for a sustained budget. Two startup reports also show that some telemetry never reached the channel. Both observations argue for measuring a controlled pilot before adding Security, System or Application.

[Evidence register](evidence/README.md) · [Checksums](SHA256SUMS.txt) · [Operational baseline](../../lab/README.md) · [Session history](../README.md)
