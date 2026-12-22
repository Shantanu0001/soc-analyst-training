# Reading the endpoint artifacts

The [reference XML](Sysmon-SOC-Lab-v1.xml) preserves the archived rules. [Review the hash discrepancy](../../docs/field-notes/endpoint-triage.md) first. There is no automatic policy installation.

The [PowerShell measurement](Measure-Sysmon.ps1) reads the local channel and prints aggregate counts. It needs a readable Sysmon log. Run in Windows PowerShell 5.1 from the repository root.

```powershell
& '.\00-infrastructure\validation\Measure-Sysmon.ps1' -Hours 24
```

The final hour ends at the newest returned record. An interval spanning an hour can still include downtime or loss. Inspect timestamps and ID 255 before estimating sustained volume. The script is a reusable adaptation of the recorded commands. Run it on Windows before depending on it for a new measurement.
