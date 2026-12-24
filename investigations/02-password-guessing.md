# 02 · Did the password attempts fail?

[Contents](../README.md) · [Previous](01-first-windows-lab.md) · [Original evidence](../records/original/README.md)

**Windows exercise 1 · TheHive case 2 · 16 May 2026**

I first called this a brute-force detection. When I went back through the evidence, I could show the shell command much more clearly than I could show what the target did with it.

## What I searched

I used a broad text search over the Sysmon XML for a Windows share command or the exercise runner. The second term could also select the test harness. I extracted the command line with `rex` and displayed the time and host beside it.

![E03 · The original filter accepted either the share command or the exercise runner](../records/original/exhibits/3-original-filter.png)

Three rows came back. Two read **04:21:06.134** and one read **05:14:18.971** in the displayed clock. The visible text described a command-shell loop with five candidate values and the current user. I had originally described a different account and number of attempts. I did not retain a target-side result for any of them.

| What I could see | Question that remained |
|---|---|
| Repeated command text and time | Did I index one record twice? Compare host, channel, record ID, log generation and original XML before removing a row. |
| A shell loop in the text | Did the child processes run, and which machine accepted each request? The result did not show individual child rows. |
| A screenshot of the test description, E09 | Did it run? A definition describes the intended exercise. The event records carry the evidence of activity. |
| Windows Security in the inventory | Did the destination log a failure? I never ran the required failure search in this case. |

## How I would investigate it now

1. Identify the computer that processed the logon. The old lab lacked a separate domain controller. A domain account in a test description cannot fill that gap.
2. Check failure auditing on that machine. Review [Security 4625](https://learn.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4625) for target account, source, logon type and status. Count distinct events before grouping by account.
3. Look for a corresponding success in 4624 and activity after it. Repeated connections from a service with an obsolete password are a competing explanation.
4. Escalate unexplained failures involving a protected account or evidence of follow-on use. Avoid locking out a service account on the basis of command text alone.

The revised [process search and proposed five-minute threshold](../records/original/searches/windows.md) serve different purposes. The threshold groups by host. It can combine unrelated failures and needs testing. The three original rows cannot validate it.

**Handover.** I found command activity consistent with the exercise. Authentication outcomes remain unknown. TheHive lists High, while the old project overview said Medium. I retained the case value and the discrepancy. [ATT&CK T1110.001](https://attack.mitre.org/techniques/T1110/001/) describes the behavior under study.

[Next · Fourteen LSASS matches](03-lsass-search.md)
