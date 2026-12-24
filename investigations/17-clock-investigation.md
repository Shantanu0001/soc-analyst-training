# 17 · Why 56 events seemed to arrive early

[Contents](../README.md) · [Previous](16-sysmon-delivery-validation.md)

**24 December 2026 · Timing investigation after the pilot**

I wanted to know how long it took a Windows record to become visible in Splunk. I subtracted the event timestamp, `_time`, from the indexing timestamp, `_indextime`. The smallest result was **−1.314 seconds**. The calculation mixes two clocks and two timestamp representations. It also stops at indexing. It does not time the first successful search.

| Index time minus event time | Events | Share |
|---|---:|---:|
| Below −1 second | 3 | 2.94% |
| −1 second to below zero | 53 | 51.96% |
| Zero to below 1 second | 37 | 36.27% |
| 1 second to below 3 | 9 | 8.82% |
| 3 seconds or more | 0 | 0% |

The median was −0.05 seconds and the mean 0.14 seconds. The 95th percentile was 2.24 seconds and the maximum 2.948 seconds. Whole-second index timestamps compared with a fractional event clock can produce small negatives. That alone would not explain a value below −1 second if both clocks and the event timestamp were otherwise correct.

## What each clock reported

**Windows, 10:26 IST.** The workgroup guest reported Local CMOS Clock, leap indicator 3, stratum 0 and no last successful sync. Windows Time was running. The configured peer was pending. VMware Tools reported periodic synchronization disabled. Both public time services answered direct measurements. I could reach them even when Windows Time had no usable sample.

**Ubuntu, 04:56 UTC.** The receiver reported an active time service and a synchronized clock. It displayed a −10.399 ms offset against its upstream source. These readings were taken at different times. Subtracting the printed wall clocks would give a meaningless result.

**Windows, 10:42–10:50 IST.** Events 35 and 37 appeared at 10:42:21. The following status queries reported a stopped service. I checked service triggers and scheduled tasks, started the service when stopped and requested a resync. Six checks over a minute showed the same external source. The service reported stratum 5 and a successful sample at 10:44:58. Its phase offset remained about −0.725 seconds.

![Three pairs of five-sample median offsets against two public time services](../lab/diagrams/clock-comparison.svg)

## Why I left this open

At 10:56 the last sync result was successful. At 11:02 and 11:07 the service still ran and showed an active peer, but the last sync error was **2, stale time data**. The last good sample stayed at 10:44:58. The peer had a long time left until its next poll. I have no proof that a single configuration option caused the behavior.

[Thirty stripchart readings](../records/2026-12-24/offsets.csv) were collected later against public services. The Ubuntu time endpoint here is a public pool. It is different from the private Splunk VM. I cannot backdate an exact correction to the pilot, so I will keep the original timestamps and correlate by record number, GUID and context.

## The next controlled measurement

1. Record the time source, recent successful sample and error state on both guests before and after a future trial. Measure both against a common reference close together. Capture any VM resume or restart.
2. Preserve the raw Sysmon payload time, Windows event creation time, Splunk event time and index time. State their precision. Compare the same marker on both systems.
3. Check the event timestamp extraction and clock uncertainty before publishing latency estimates. Recheck after a normal polling interval. Do not edit earlier events to make their timing look plausible.

**Stopping point.** Sysmon remained running automatically. The forwarder was stopped and manual. No evidence here establishes a full day of operation, a completed restore or a successful restart test. I can study the open cloud case while the Windows measurement is pending.

[Windows Time reference](https://learn.microsoft.com/en-us/windows-server/networking/windows-time-service/windows-time-service-tools-and-settings) · [Pilot numbers](../records/2026-12-24/README.md)

[Next case · Who received access?](next-cloudtrail-identity-review.md) · [Practice plan](../practice/README.md)
