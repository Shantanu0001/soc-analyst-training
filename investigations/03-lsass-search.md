# 03 · Fourteen matches for LSASS

[Contents](../README.md) · [Previous](02-password-guessing.md) · [Original evidence](../records/original/README.md)

**Windows exercise 2 · TheHive case 3 · 16 May 2026**

LSASS is the Windows process that handles authentication. My first search put the word `CRITICAL` beside every result. I had written that value into the query myself. The most useful part of reviewing these results was finding out how many rows the label misrepresented.

![E04 · The original search added the technique and severity after matching command text](../records/original/exhibits/4-broad-search.png)

## Reconstructing the results

E04–E06 show three views of **one 14-row search**. I searched for terms associated with LSASS and a diagnostic utility. Five rows showed LSASS starting. Four were from the previous day in pairs with matching times. The fifth included an unusual parent relationship. Nine rows remained for review. I could not count nine successful memory acquisitions from them.

| Displayed time on 16 May | What I recognized in the saved results | Limit |
|---|---|---|
| 05:23:19–05:23:23 | A shell invoking a diagnostic tool, a Windows component, a reference to an offline parser and a script | A command line can mention a file that does not exist. The visible shell row lacks the claimed grandparent. |
| 05:23:27–05:23:39 | Further diagnostic and runtime utility references, ending with a separate diagnostic test | Several exercises ran close together. I could not join a remote thread to a particular file operation by proximity. |
| Around the same test | E08, a raw process creation for LSASS with LSASS as its recorded parent | An unusual parent relationship deserves investigation. This was the wrong record to quote as a utility hash or as proof of a memory read. |

The old notes proposed process reflection to explain the last row. I would need the process GUIDs, the related events and the exact test timeline to evaluate that explanation. E10 is another test definition. It cannot supply those missing links.

## Which record answers which question?

![Process creation, handle access, file creation and subsequent use require separate evidence](../lab/diagrams/lsass-evidence.svg)

I separated three searches in the [Windows notebook](../records/original/searches/windows.md). One narrows candidate command lines. Another keeps unusual LSASS starts visible. A third looks for process access when ID 10 exists. Excluding the normal image path from the first search alone would hide the interesting parent relationship.

I would preserve the source image, signer, account, parent and process GUIDs, inspect rights on the handle and correlate any file creation with the responsible process. Legitimate diagnostics and endpoint security software also interact with protected processes. A familiar filename cannot establish trust.

**Handover.** The lab generated relevant process activity. The screenshots establish neither a successful read nor credential theft. I would ask the incident lead to assess any unexplained privileged access and confirm authority before isolating a system. The [November investigation](13-sysmon-process-access.md) finally let me inspect real access masks on a different endpoint. It cannot repair missing evidence from May.

[ATT&CK T1003.001](https://attack.mitre.org/techniques/T1003/001/) · [Microsoft process rights](https://learn.microsoft.com/en-us/windows/win32/procthread/process-security-and-access-rights)

[Next · Encoded PowerShell](04-encoded-powershell.md)
