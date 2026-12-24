# Security operations lab

I started with a Windows 10 guest and a question. Could I see an exercise in Splunk and explain what happened to another analyst? My first searches found plenty of matches. One of them labeled the authentication service itself as critical. That mistake shaped the next version of the lab.

**[Start at chapter 1](investigations/01-first-windows-lab.md)** · [Original evidence](records/original/README.md) · [Search notebook](records/original/searches/README.md) · [Engineering records](records/README.md)

The order below follows the original projects, then the dated repairs. The first dated case is from 15 May 2026. January and February are dates on the packet exercises. I have kept the training cases separate from the lab's own incidents. All work here is from a personal training environment.

## First Windows lab · May 2026

| Chapter | Investigation |
|---|---|
| [01 · The first Windows lab](investigations/01-first-windows-lab.md) | How did Windows events reach Splunk? |
| [02 · Password guessing](investigations/02-password-guessing.md) | Did the target actually reject a login? |
| [03 · Fourteen LSASS matches](investigations/03-lsass-search.md) | How many of the 14 hits were the target itself? |
| [04 · Encoded PowerShell](investigations/04-encoded-powershell.md) | What did the switch tell me about intent? |
| [05 · TheHive handover](investigations/05-thehive-handover.md) | What survived in the four case records? |

## Historical data · Splunk BOTSv3

| Chapter | Investigation |
|---|---|
| [06 · BOTSv3 inventory](investigations/06-botsv3-inventory.md) | Why were there two different event totals? |
| [07 · Web, DNS and transfers](investigations/07-web-dns-and-transfers.md) | Which of 447 HTTP failures deserved attention? |
| [08 · AWS and Windows logons](investigations/08-cloud-and-logons.md) | Can two requests in one second establish persistence? |

## Packet investigations · Zeek and TShark

| Chapter | Investigation |
|---|---|
| [09 · January packet investigation](investigations/09-january-packet-analysis.md) | Which workstation contacted the alert address? |
| [10 · February packet investigation](investigations/10-february-packet-analysis.md) | What was really on TCP 443? |

## Rebuilding the lab · October and November

| Chapter | Investigation |
|---|---|
| [11 · Preserving the original work](investigations/11-preserving-the-original-work.md) | Why did the public clone miss a whole project? |
| [12 · Network and Splunk repairs](investigations/12-network-repair-and-splunk-upgrade.md) | Why did every port initially look filtered? |
| [13 · Remote threads and LSASS](investigations/13-sysmon-process-access.md) | What rights did processes obtain on LSASS? |

## Restoring search and proving delivery · December

| Chapter | Investigation |
|---|---|
| [14 · Search recovery and data loss](investigations/14-splunk-search-recovery.md) | Was the data missing, blocked or outside the time range? |
| [15 · The failed pilot](investigations/15-forwarder-startup-failure.md) | Why did both a TLS probe and a service start fail? |
| [16 · The first successful delivery](investigations/16-sysmon-delivery-validation.md) | Could I find the exact Windows event in Splunk? |
| [17 · Investigating the clocks](investigations/17-clock-investigation.md) | Why did some events appear to arrive early? |

## Where I stopped on 24 December 2026

The replacement Windows 11 guest sent 102 distinct, consecutive Sysmon records to `win_sysmon` during a short test. I matched a known process on both sides. I then stopped the forwarder. I still need to check restart behavior, startup losses and the two clocks.

- [Infrastructure and diagrams](lab/README.md) · [Forwarding runbook](lab/runbooks/sysmon-forwarding.md) · [Reference policy and measurement](lab/validation/README.md)
- [Corrections to the first reports](records/original/corrections.md) · [History and publication](records/history.md) · [Checks and AI assistance](records/method.md) · [Sources](records/sources.md)
- [Open AWS case](investigations/next-cloudtrail-identity-review.md) · [Practice plan](practice/README.md) · [Change history](CHANGELOG.md)

You can follow the evidence in a browser without running any commands. Use the records to check the measurements and follow the methods behind each chapter.
