# Pilot results · 23–24 December 2026

[First attempt](../../investigations/15-forwarder-startup-failure.md) · [Settings](../2026-12-23/README.md) · [Successful retry](../../investigations/16-sysmon-delivery-validation.md) · [Record index](../README.md)

These summaries come from the Windows console, Ubuntu receiver logs and Splunk search screens. Two CSVs transcribe aggregate results. The [later clock measurements](offsets.csv) contain 30 individual values. [Chapter 17](../../investigations/17-clock-investigation.md) explains them. They do not contain the raw events. Names, identifiers for process instances, certificate material, raw commands and unique test strings remain private.

## How to read the two attempts

| UTC | Observation | Interpretation |
|---|---|---|
| 23 Dec 13:38–13:41 | Effective SSL listener on 9997. Three loopback rejections attributed to `acceptFrom`. | Local probe used an excluded source. A separate Windows client passed the positive TLS test. |
| 23 Dec 14:42:27–14:43:30 | Start pending, timeout, then Windows event 7034 and service exit 1067. No matching ordinary-index arrivals. | Logs implicated secret-file access. A narrower permission repair preceded the retry. |
| 24 Dec 04:40:15–04:41:54 | A service-owned connection and one matching process creation. Clean shutdown. | Delivery confirmed for this interval. No restart test or continuous collection claim. |

## Reading the search results

| Measure | Result |
|---|---|
| Sysmon XML input | One Windows host and one source type, `XmlWinEventLog:Microsoft-Windows-Sysmon/Operational` |
| Test | One sent marker and zero separate control rows. Process creation, record 61238, matching process GUID and payload time. |
| Sequence | 102 total, 102 parsed, 102 distinct. First 61210, last 61311. |
| [Events by ID](events.csv) | 72 registry object creates or deletes, 12 process exits, 10 starts, 3 remote threads, 2 registry value sets, 2 DNS queries and 1 process access. |
| [Index time minus event time](timing.csv) | Minimum −1.314 s, median −0.05 s, mean 0.14 s, p95 2.24 s, maximum 2.948 s. Blank CSV bounds are open ends. The last empty bucket follows from the maximum. |
| Usage | 114,382 bytes in the day's returned usage rows, all assigned to `win_sysmon`. Configured allowance 524,288,000 bytes. |

## Recheck the sample

[Five checks for delivery, timing and license usage](validation-searches.md)

The original search started at index time 1798087200 and ended at the time of each search. These adapted examples use the same lower bound and a fixed upper cutoff of 05:00 UTC for repeatability. They have not been run with that cutoff. Compare the first inventory with the recorded sample before interpreting the rest. Check access, retention, clock assumptions and whether new records arrived. The broad event-time window lets older records appear.

[Inventory and record counts](review.spl) contains two separate searches. The second checks one channel from the single host observed. Split by host, channel and log generation before using this approach on wider data. The aggregate files cannot reproduce marker identity, raw ordering or individual clock readings.

For the marker, search the actual stored test strings privately. Compare the XML fields with the local event. For license usage, use the [usage search](../2026-12-22/queries/pilot-volume.spl) for the correct license day. An empty result does not establish zero usage.

[Checksums](SHA256SUMS.txt) · [Publication method](../method.md)
