# Investigating four Sysmon errors across two boots

[December checkpoint](README.md) · [Counts by event ID](evidence/events.csv) · [Driver reports](evidence/queue.csv)

## Scope and collection

The Windows 11 Pro endpoint reported build 10.0.26300. Sysmon was running automatically with schema 4.91 and the same reported policy hash as in November. The operational channel was enabled, circular and capped at 64 MiB. The 14:18 check showed 40,418 retained records. A later filtered query covered a shorter interval within that channel.

I used elevated Windows PowerShell and a 24-hour lookback. The records actually returned span **12:53:47–14:21:37** local time on 22 December, only 87 minutes and 50 seconds. The newest record anchors the final-hour comparison. A 1.48-hour uptime reading describes the latest boot. The query also includes records preceding that boot.

| Measurement | Available interval | Final hour, 13:21:37–14:21:37 |
|---|---:|---:|
| Retained events | 17,488 | 8,339 |
| Estimated UTF-8 XML | 20.148 MiB | 9.437 MiB |
| File creations | 6,715 | 4,516 |
| Registry key and value events | 6,513 | 2,447 |
| ID 255 reports | 4 | 0 |

```mermaid
pie title Final hour of retained events
    "File creation" : 4516
    "Registry keys" : 1909
    "Registry values" : 538
    "Process start and end" : 1002
    "Other events" : 374
```

File and registry events contributed roughly 83.5% of the final-hour count. Examine the top writers, parent processes and target classes over idle and update periods before considering exclusions. A count alone cannot distinguish routine maintenance from useful security signals.

## Timeline and competing explanations

Times below use Windows local time, UTC+05:30 as corroborated by Sysmon UTC fields. Server log times in the search report are UTC.

| Local time | Provider and event | What it supports |
|---|---|---|
| 12:53:29–42 | Kernel-General 12, Kernel-Power 41, EventLog 6008 and 6005 | First boot followed a prior unclean shutdown reported for 9 November at 17:19:05. The cause remains unknown. |
| 12:53:47 | Sysmon 4 then 255 QUEUE | Service start followed within milliseconds by the first loss report. |
| 12:54:01–03 | User32 1074 and EventLog 6006 | TrustedInstaller requested a planned OS upgrade restart as SYSTEM. The event log stopped. |
| 12:54:08 | Kernel-General 13 and two Sysmon 255 records | Both configuration messages carried the same UTC timestamp, 07:24:08.911. They reported a write-protection error while opening service configuration. |
| 12:54:17–26 | Kernel-General 12, Wininit 12, EventLog 6005 | Second boot and event logging resumed. Wininit separately reported protected LSASS. |
| 12:54:30 | Sysmon 4 and 255 QUEUE | Second start and second loss report. |

A different provider, Hyper-V-Hypervisor, emitted its own ID 41 on both boots for unavailable VMX. Grouping solely by ID would misclassify that condition as a power event. The later virtual NVMe disk reported online, healthy and writable. NTFS reported healthy with 73,611,509,760 bytes free. A persistent read-only volume is unsupported by those checks. A transient shutdown condition remains plausible.

## What the queue counters mean

The two lines reported queue size 50,000 and byte figures of 53,171,266 and 53,805,998. Each list of category counters sums to 16,383. Registry entries dominate at 15,315 and 15,407. The logs do not identify unique dropped records or establish how many would have passed the active filters. Keep those counters separate from retained events, forwarded events and billable volume.

The absence of further errors in the final hour only bounds the observation. Repeat on an ordinary reboot, collect the same provider sequence and compare idle, startup and maintenance windows. Preserve the original settings until evidence supports a change. Escalate recurrent loss or configuration errors before relying on the stream.

## Reproduction and sizing

Run [Measure-Sysmon.ps1](../../../00-infrastructure/validation/Measure-Sysmon.ps1) in an elevated PowerShell session on the lab guest. This reusable version freezes the time bounds, checks for errors and outputs aggregate data. The historical session used interactive commands. Check the local System log for the providers above around any reported failure.

The estimate sums UTF-8 bytes of `ToXml()` and divides by 1,048,576. The unrounded final-hour byte count projected to **75.499 MiB over eight hours** and **226.497 MiB over 24 hours** at constant load. These estimates cannot predict maintenance spikes, filtered drops, backlog or actual licensed bytes. Use the [pilot measurements](../../../00-infrastructure/runbooks/pilot.md) to decide whether to expand.
