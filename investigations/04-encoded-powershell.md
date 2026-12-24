# 04 · What the encoded PowerShell contained

[Contents](../README.md) · [Previous](03-lsass-search.md) · [Original evidence](../records/original/README.md)

**Windows exercise 3 · TheHive case 4 · 16 May 2026**

I needed a known example that would tell me whether my search could recognize an encoded command. I included a harmless message of my own. That gave me something to check against the result.

![E07 · The original search used two text patterns to identify encoded command lines](../records/original/exhibits/7-encoding.png)

| Displayed time | What I found |
|---|---|
| 05:00:46 | A short encoded argument. The saved analysis reports a bare expression alias. The string alone supplies no downloaded content. |
| 05:01:39 and 05:02:19 | Two short examples beginning with a console output command in the recorded interpretation. |
| 05:38:47 | My longer manual example. E11 supplies the console context for the harmless lab message. |

The search returned four events. The exercise numbers are teaching order. In the clock shown above, three PowerShell examples came before the cluster of LSASS results.

## The search had three versions

The May screenshot, the early README and the later saved SPL differ. The May Git file also checks the image name. I kept the [version comparison](../records/original/searches/windows.md) beside the revised expressions. A broad substring can match a harmless option such as `-Encoding`. A very short switch can appear in unrelated programs. The later expression checks the executable, an option boundary and a Base64-like argument. It includes both Windows PowerShell and PowerShell Core. The original notes describe offline examples. I have no fresh Splunk result for that revision.

**Review method.** Preserve the original text. If authorized, interpret a copy of the argument as data in an isolated viewer. Never execute the result. Check the parent, account, signer, change ticket, script-block records and subsequent network or file activity. [PowerShell logging](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_logging?view=powershell-5.1) describes event 4104. I did not review it here.

**Handover.** I can show an encoded invocation and explain my manual example. The query did not establish malicious intent. A deployment tool could produce a similar switch. I would escalate if the content or subsequent behavior were harmful, or an unexpected account ran it with elevated privileges.

[Revised search and limits](../records/original/searches/windows.md) · [ATT&CK T1059.001](https://attack.mitre.org/techniques/T1059/001/)

[Next · TheHive handover](05-thehive-handover.md)
