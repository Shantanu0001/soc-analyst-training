# 05 · What I handed over in TheHive

[Contents](../README.md) · [Previous](04-encoded-powershell.md) · [Original evidence](../records/original/README.md)

**15–16 May 2026 · Case management on Kali**

I opened a test alert to check the case workflow on 15 May. On 16 May I opened three lab cases by hand. The queue screenshot turned out to be better evidence than my original description of the cases as resolved.

![E12 · TheHive queue showing four cases, their severity, status and task and observable counters](../records/original/exhibits/12-case-queue.png)

| Case | First displayed date and time | Severity | Tasks / observables | Status shown |
|---|---|---|---|---|
| 1 · Test login | 15 May 11:50 | Medium | 0 / 0 | New |
| 2 · Suspected password guessing | 16 May 11:18 | High | 3 / 2 | New |
| 3 · LSASS activity | 16 May 11:28 | Critical | 4 / 4 | New |
| 4 · Encoded PowerShell | 16 May 11:48 | High | 4 / 2 | New |

The queue shows 11 task entries and eight observable entries across the exercises. E13 shows the General tab of case 3, including its description and Amber handling labels. The task counters tell me someone added entries. I cannot reconstruct their contents, completion, analyst decisions or approvals from the General tab. All four rows show zero linked alerts. I did not reconcile the time zones of the two interfaces.

## The note I would give the next analyst today

> **Case 3 · Retrospective handover.** During an authorized exercise on the Windows evaluation guest, a command search returned 14 rows. Five concern the target process itself. One raw start event has an unusual parent. Preserve the original records and correlate both process GUIDs. Ask the endpoint owner for access and file evidence. If the same pattern occurs outside the exercise window, involve the incident lead before any disruptive action. Keep the outcome open until those checks are documented.

This note was written during review. I have no evidence that it was entered into TheHive. For another case I would save the assignment, task outcomes, observable sources, decision, approval and closure time together.

**What changed next.** In the first project I already knew what I had tried to generate. In the second I had to decide where to start without that advantage.

[Next · BOTSv3 inventory](06-botsv3-inventory.md)
