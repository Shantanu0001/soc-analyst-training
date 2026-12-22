# Reviewing the earlier investigations

[Portfolio](../README.md) · [Current telemetry](../docs/field-notes/endpoint-triage.md)

These are retrospective analyses of training exercises preserved on 1 November 2026. The original Windows environment has since changed. Historical detections need fresh tests against the replacement pipeline. Raw captures, user identifiers, unreviewed commands and third-party dataset files stay outside this edition.

## Windows detection lab

| Hypothesis | Earlier evidence | Analyst decision and next test |
|---|---|---|
| Repeated login attempts | Process creation showed a command loop. A details screen displayed a test definition. The original exercise lacked correlated failure events. | Treat as attempted execution. Establish target-side 4625 records, logon type, source and time before classifying authentication failures. Compare with a legitimate retry. |
| Suspicious LSASS interaction | A broad search returned 14 rows. Five were LSASS self-start matches. The displayed raw row illustrated a start. Process access evidence was missing from that exercise. | Separate process starts, remote threads and access. Re-evaluate with the [new access sample](../docs/field-notes/endpoint-triage.md) as context. A process handle alone cannot establish a dump. |
| Encoded PowerShell | Process command lines matched a switch pattern. The archived query and original displays had differing coverage. | Compare benign administrative use, parent, account, script-block telemetry and resulting behavior. Record exact query revisions before scoring precision. |

TheHive showed cases in the New state. The visible General tab did not demonstrate completed tasks, adjudicated observables or resolution. A future case needs a timeline, evidence references, escalation rationale, containment decision and closure criteria.

## BOTSv3 · Questions the counts could answer

I reviewed [Splunk's Boss of the SOC v3 training dataset](https://github.com/splunk/botsv3). The earlier inventory covered 107 sourcetypes. A recent-time search obscured that history until the [December time-range check](../docs/engineering-checkpoints/2026-12-22/search.md).

| Evidence | Finding | Next discriminating check |
|---|---|---|
| HTTP and DNS | 447 HTTP 404s across 114 destination and path rows included ordinary static assets and clustered PHP names. | Separate requesting source from target. Correlate the same paths with successful responses and server-side activity. Validate the baseline before interpreting long DNS names. |
| Traffic volume | One pair exceeded 100 MB in the historical summary. | Check direction, protocol semantics and destination ownership. Bytes alone do not identify the content transferred. |
| Cloud audit | 6,571 CloudTrail rows included a user creation and an access-key creation within the same second. | Compare target principal, actor, authorization, policy attachments and subsequent credential use. |
| Windows logons | Three failure records yielded six grouped account values. Successful logons were dominated by services. | Count distinct events before expanding multivalue fields. Correlate on the same account, source, destination and time. Three records cannot support a broad brute-force claim. |

The original activity classifier returned four groups. Its buckets were search labels, with benign events among them. They cannot establish a five-stage intrusion. The following reusable **follow-up query** was drafted for this edition. Validate field availability on the dataset before interpreting it.

```spl
index=botsv3 sourcetype=stream:http earliest=1 latest=now
| stats count AS requests count(eval(status=404)) AS misses count(eval(status=200)) AS successes BY src_ip dest_ip uri_path
| where misses>0
| sort 0 - misses
```

Preview the raw field names privately first. Grouping by a missing field can silently drop the relevant events. A 200 and a 404 for a shared path still need ordering and content review.

## Zeek and TShark · Two training captures

**31 January exercise.** I traced a supplied network lead through Zeek connection records, joined DNS answers by time, checked Kerberos principals and compared Ethernet source addresses in TShark. A SAMR response supplied an identity lead. Tie the response to its request and account before assigning a person. The packet capture's visibility limits scope.

**28 February exercise.** I compared the destination's connections on port 443 with the TLS log, used other TLS sessions as a control and reviewed the reconstructed stream. HTTP framing in the selected stream supported a protocol mismatch. Port number or absence from a TLS log alone would be weak evidence. Kerberos and a single-user SAMR lookup preceded the first flagged connection by about 28 seconds. Their sequence fits normal logon behavior. The captured calls did not establish domain-wide enumeration.

Both exercises concerned a NetSupport scenario. The source URLs and redistribution permissions for the exact capture files remain unverified. Only analysis is included here. No packet data, identities, indicators or answer screenshots are distributed.
