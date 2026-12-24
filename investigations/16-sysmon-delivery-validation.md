# 16 · Tracing a Sysmon process event from Windows to Splunk

[Home](../README.md) · [Previous investigation](15-forwarder-startup-failure.md) · 24 December 2026

I needed a test I could recognize at both ends. I chose a harmless process that printed a unique string. I kept a second string aside as a control. If the search returned that second string, I would need to explain the match before trusting the test.

![The receiver refused the loopback test, the Windows client validated the receiver, and a later forwarder run delivered the marker to the index.](../lab/diagrams/forwarder-startup-sequence.svg)

## What happened during the 99 seconds

| UTC | What I observed |
|---|---|
| 04:40:15 | I started the forwarder with the corrected permission. The service reached Running after eight seconds. |
| 04:40:30 | First event time in the indexed sample. The pilot checked the connection belonged to the service over a 20-second interval. |
| 04:40:46.212 | Sysmon recorded the test process as Event ID 1, record 61238. I allowed another minute for delivery. |
| 04:41:49 | Last event time in the indexed sample. |
| 04:41:54 | The pilot ended. The forwarder was stopped, manual, with process ID zero and both exit codes zero. Sysmon was still running. |

I searched the new entries in both forwarder logs for decryption failures, permission errors, TLS failures, input errors and fatal messages. None matched. The local check found no new Sysmon 255 in the most recent 3,000 records since the start. One possible event log checkpoint item appeared. I left it intact.

## The search page stopped responding

Pressing Enter did nothing. A hard refresh made the problem visible. Splunk Web would no longer load. The SSH tunnel from Kali had stopped. I reopened it and repeated the searches, leaving the forwarder stopped.

The tunnel carried my browser session. The Windows guest had its own connection to the receiver. That distinction saved me from repeating a test that had already delivered its data.

## Matching the event

The search showed event times from 04:40:30 to 04:41:49 on the Splunk display. The session itself ran from 04:40:15 to 04:41:54 UTC. I searched the ordinary indexes for arrivals starting 15 seconds before the test. One host and one XML Sysmon sourcetype appeared in `win_sysmon`. I searched for both strings. One row matched the sent string. The unused control returned no separate row.

I compared the event ID, record number, process GUID and the UTC time in the Sysmon payload with the Windows event. All four agreed. Splunk displayed `_time` as 04:40:46.226, 14 milliseconds later than the payload time. That difference is between two event timestamps. It does not measure how long the network took.

**102 indexed records, 102 distinct record IDs.** The first ID was 61210 and the last was 61311. Counting both ends gives 102. Every record parsed. That rules out missing numbers and duplicates inside this one observed range. A driver can still drop activity before it ever gets a record number. The test also says nothing about either side of the window.

The daily license search reported 114,382 bytes for `win_sysmon`. That is about 0.109 MiB, or 0.0218% of the configured pool. The interface rounded it to 0 MB and showed 0.022%. It reported zero current warnings. The four older warnings remained visible in history.

## Why did some events appear to arrive early?

I compared the time Splunk assigned to each event with the time it indexed that event. For 56 of the 102 events, subtracting `_time` from `_indextime` gave a negative number. Three were more than one second below zero. The smallest difference was −1.314 seconds. Before using these values as a performance measure, I needed to check the clocks and the precision of both timestamps.

Ubuntu reported synchronized time. Windows initially reported its local clock and no successful synchronization. After a resync, I saw an active external peer. Later reports showed stale data. Three rounds of measurements against two public time services stayed roughly 0.67 to 0.76 seconds from zero in magnitude.

Those checks happened later. Neither public server was my Splunk VM. I cannot reconstruct the exact offset between the two guests during the pilot. For now I use the event identifiers and allow for timing uncertainty when I correlate activity.

[Counts, timing, verification queries and evidence limits](../records/2026-12-24/README.md)

## Where I stopped

I found one indexed copy of the test event in the intended index. I left the service stopped. I still need to test a restart, measure a full day of usage, recheck startup loss and reconcile the active Sysmon policy with the archived copy.

[Next · Investigating the clocks](17-clock-investigation.md)
