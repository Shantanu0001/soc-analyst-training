# 13 · Investigating remote threads and LSASS access with Sysmon

[Home](../README.md) · [Previous investigation](12-network-repair-and-splunk-upgrade.md) · 3–5 November 2026

A running sensor can still miss the activity I want to investigate. I tested it locally before adding the network or Splunk to the problem. That gave me a way to tell whether an event was missing at the source or disappeared later.

[3 November baseline](../records/2026-11-03/README.md) · [5 November follow-up](../records/2026-11-05/README.md) · [Reference policy](../lab/validation/Sysmon-SOC-Lab-v1.xml)

## A baseline before changing the rules

Before the change, the running service had no custom rules. Network logging was disabled. In the pre-change 24-hour size sample the 3,203 retained records consisted of 1,823 starts, 1,377 exits and three service events. Their estimated XML size was 4.745 MiB.

I saved the service configuration, exported the installed schema and matched event names to available fields. The manifest reported schema 4.91 and binary version 18. The file version was 10.0.26100.8521. I parsed the new XML before applying it. Sysmon then validated the policy, reported the update and showed network logging enabled.

The reference XML includes 16 network process suffixes, 18 file suffixes, eight registry path fragments and one access target. Process starts, exits, remote threads, WMI, DNS and tampering use empty exclusion lists. Image loading stayed off. These choices limit noisier channels while retaining process context. Suffix and substring filters can match unintended names. Test boundary cases before relying on them.

**Which policy was running?** The archived XML's SHA-256 differs from the configuration hash printed by Sysmon. The November and December runtime reports agree with each other. No byte-identical match between the active file and the archive has been established. Compare the live file directly with `Get-FileHash` before deploying this example. Preserve both copies if they differ.

## Functional checks on 3 November

| IDs | Action and expected signal | Observed |
|---|---|---|
| 1 and 5 | Start a benign command interpreter and exit with code zero. Match the PID in the short test window. | Creation with command line and termination for the same process |
| 3 | Test SSH port connectivity to the lab server from PowerShell. | PowerShell, expected destination and port |
| 11 | Create a temporary script file and remove it without execution. | Creation at the test path |
| 12 and 13 | Create a temporary registry subkey, set an inert marker and remove it. | Key creation, value set and key deletion |
| 19 and 20 | Create an unbound WMI filter and consumer, then remove both. | Creation and deletion events for each. Cleanup confirmed |
| 22 | Resolve a unique subdomain of example.com. | Query name recorded. Resolution success was irrelevant |

IDs 8 and 10 occurred during ordinary activity. Controlled tests for registry rename (14), WMI binding (21) and process tampering (25) remain open. Avoid treating configured coverage as an observed alert.

## Why a remote thread caught my attention

A remote thread event means that one process started a thread in another process. I wanted to know which programs were involved and why the targets were running. A process ID can be reused. The process GUID identifies the instance I wanted to follow.

### 5 November

For each ID 8 record I used the target process GUID to find the corresponding ID 1. I checked the executable paths, signatures, parent process and common start routine.

| Target | Process start | Thread event | Context |
|---|---|---|---|
| tzsync.exe | 12:31:31 | 12:32:29 | Scheduled time zone task |
| Defrag.exe | 12:44:32 | 12:48:49 | Scheduled volume maintenance |

Both came from `csrss.exe` and resolved to `KERNELBASE.dll!CtrlRoutine`. Both targets had the task scheduling service as parent. All three on-disk images had valid Microsoft signatures when checked. This is consistent with ordinary system activity. A valid signature cannot explain a thread by itself. The December sample's 75 ID 8 records were not individually classified.

## What access did the programs get?

An access mask records permissions as bits in a number. I checked each mask for the bit that allows a process to read memory. This was the missing check in the original LSASS exercise.

All 282 records in the final ID 10 sample targeted LSASS. The rule itself filtered for this target. The result cannot establish which other processes were accessed.

| Granted access | Records | Memory-read bit present |
|---|---:|---|
| `0x1000` | 250 | No |
| `0x2000` | 27 | No |
| `0x101000` | 5 | No |

No mask was missing. The bitwise check against `0x0010` was negative for all three mask values. The result is limited to these recorded access rights.

An earlier 267-record pull mapped two service-host PIDs to Local Session Manager and SysMain. This snapshot cannot rule out PID reuse. Other observed paths included Defender, Edge Update, VMware Tools and WMI. The persistent files checked had valid publisher signatures. A temporary updater had disappeared. Its GUID linked to an updater setup parent with a consistent session argument. The chain supports an update explanation while leaving the temporary file's signature unknown.

No broad exclusion was added. For recurrence, correlate process GUID, parent lineage, signer, rights and timing. Escalate unexplained path or ancestry changes and recheck event loss before narrowing coverage.

[Microsoft Sysmon event reference](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events) · [Windows process access rights](https://learn.microsoft.com/en-us/windows/desktop/ProcThread/process-security-and-access-rights)

I could now explain two thread events and the access rights in one sample. I still needed an ordinary Splunk search that worked.

[What I checked on 9 November](../records/2026-11-09/README.md) · [Next · Why the search returned zero](14-splunk-search-recovery.md)
