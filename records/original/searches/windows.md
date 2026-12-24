# Windows · three exercises and six searches

[Notebook](README.md) · [Exhibits](../README.md)

The archived Windows files carry a 16 May date and a 31 October review date. These are the reviewed expressions. The screenshots in chapters 2–4 show the earlier filters. Labels such as CRITICAL and suggested actions are historical text inserted by the author. A match requires independent assessment. Several searches extract XML fields without enforcing event ID 1. Check that event type before reporting a process start. The proposed failure threshold can mix users on one machine.

## Why the old files matter

| Case | May screenshot | May Git search | Archived review |
|---|---|---|---|
| Authentication | Share command or exercise harness | Share command alone | Explicit user argument required, plus a separate failure threshold |
| LSASS | Two broad command terms and a fixed severity | Similar terms with an analyst note | Candidate filter, separate unusual-parent and access searches |
| PowerShell | Two command-line substrings | Also filters on a PowerShell-like image | Checks the interpreter and a flag boundary |

Use these differences to explain why the counts on one screenshot cannot validate all versions. The private copies preserve the saved May and October query files.

## Shell activity · E03, revised fields

```spl
index=main source="WinEventLog:Microsoft-Windows-Sysmon/Operational"
| rex field=_raw "<Data Name='CommandLine'>(?<CommandLine>[^<]+)"
| rex field=_raw "<Data Name='Image'>(?<Image>[^<]+)"
| rex field=_raw "<Data Name='ParentImage'>(?<ParentImage>[^<]+)"
| search CommandLine="*net use*" CommandLine="*/user:*"
| eval mitre_technique="T1110.001 - Brute Force: Password Guessing"
| eval tactic="Credential Access"
| eval alert="net use with explicit credentials (possible password guessing)"
| table _time host Image CommandLine ParentImage mitre_technique tactic alert
| sort -_time
```

## Failure threshold · proposed, no lab result

```spl
index=main sourcetype="WinEventLog:Security" EventCode=4625
| bin _time span=5m
| stats count AS failures dc(Account_Name) AS accounts values(Source_Network_Address) AS src BY _time host
| where failures >= 5
```

## Command indicators · revised after E04–E06

```spl
index=main source="WinEventLog:Microsoft-Windows-Sysmon/Operational"
| rex field=_raw "<Data Name='CommandLine'>(?<CommandLine>[^<]+)"
| rex field=_raw "<Data Name='Image'>(?<Image>[^<]+)"
| rex field=_raw "<Data Name='ParentImage'>(?<ParentImage>[^<]+)"
| rex field=_raw "<Data Name='IntegrityLevel'>(?<IntegrityLevel>[^<]+)"
| search CommandLine="*lsass*" OR CommandLine="*procdump*" OR CommandLine="*comsvcs*MiniDump*" OR CommandLine="*sekurlsa*" OR CommandLine="*rdrleakdiag*" OR CommandLine="*createdump*"
| where lower(Image)!="c:\\windows\\system32\\lsass.exe"
| eval mitre_technique="T1003.001 - OS Credential Dumping: LSASS Memory"
| eval severity="CRITICAL"
| eval analyst_note="Escalate to L2 now and follow the IR playbook for host isolation."
| table _time host Image CommandLine ParentImage IntegrityLevel mitre_technique severity analyst_note
| sort -_time
```

## Unusual parent · follow-up on E08

```spl
index=main source="WinEventLog:Microsoft-Windows-Sysmon/Operational"
| rex field=_raw "<Data Name='Image'>(?<Image>[^<]+)"
| rex field=_raw "<Data Name='ParentImage'>(?<ParentImage>[^<]+)"
| search Image="*\\lsass.exe" NOT ParentImage="*\\wininit.exe"
| table _time host Image ParentImage
```

## Process access · absent in the May sample, proposed

```spl
index=main source="WinEventLog:Microsoft-Windows-Sysmon/Operational" "<EventID>10</EventID>"
| rex field=_raw "<Data Name='SourceImage'>(?<SourceImage>[^<]+)"
| rex field=_raw "<Data Name='TargetImage'>(?<TargetImage>[^<]+)"
| rex field=_raw "<Data Name='GrantedAccess'>(?<GrantedAccess>[^<]+)"
| search TargetImage="*\\lsass.exe"
| table _time host SourceImage TargetImage GrantedAccess
```

## PowerShell flags · offline revision of E07

```spl
index=main source="WinEventLog:Microsoft-Windows-Sysmon/Operational"
| rex field=_raw "<Data Name='CommandLine'>(?<CommandLine>[^<]+)"
| rex field=_raw "<Data Name='Image'>(?<Image>[^<]+)"
| rex field=_raw "<Data Name='ParentImage'>(?<ParentImage>[^<]+)"
| regex CommandLine="(?i)\\s[-/](e|ec|en|enc|enco|encod|encode|encoded|encodedc\\w*)\\s+[A-Za-z0-9+/=]{4,}"
| search Image="*\\powershell.exe" OR Image="*\\pwsh.exe"
| eval mitre_technique="T1059.001 - PowerShell (encoded command)"
| eval tactic="Execution"
| eval risk="HIGH"
| eval next_step="Decode the Base64 (UTF-16LE). Check for IEX, DownloadString, WebClient, C2 patterns."
| table _time host Image CommandLine ParentImage mitre_technique tactic risk next_step
| sort -_time
```
