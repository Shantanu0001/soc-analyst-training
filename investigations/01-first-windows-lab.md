# 01 · How I got my first Windows events into Splunk

[Contents](../README.md) · [Original evidence](../records/original/README.md)

My first question was simple. If I started a program on a Windows machine, could I find it from a different machine, explain what started it and hand the result to someone else?

The first dated item I can point to is a test case in TheHive on **15 May 2026**. The next day I had three exercise cases, screenshots of searches and the first Git upload. I had already set up the machines by then. I do not have a reliable date for the first install.

## The first setup

I ran VMware Workstation on a Windows 11 host. The machine I monitored was a separate Windows 10 evaluation guest. I mention the distinction because Windows 11 later became the monitored guest, too.

![Original VMware guests and the two separate steps for sending events and recording cases](../lab/diagrams/first-lab.svg)

| Where | What I used | Why |
|---|---|---|
| Windows 10 guest | Sysmon with a configuration credited to SwiftOnSecurity, Windows Event Log and Splunk Universal Forwarder | Record process activity locally, then send the records off the endpoint. |
| Ubuntu Server 22.04 | Splunk Enterprise 10.2.3 in the original notes, TCP 9997 for the data and 8000 for the web interface | Search one index called `main`. I also used Ubuntu for offline packet analysis. |
| Kali Linux | TheHive 5.7.2-1 running in Docker, with a trial banner visible | Open and classify cases by hand. I have no record of an automated Splunk integration. |
| Windows host | Browser and analyst tools | Review events and write up the findings. |

This is a reconstruction of the lab I used. I would choose supported releases for a new build. The original forwarder settings, exact Sysmon rules, add-on versions, network isolation and transport encryption remain unverified. The December TLS settings belong to the replacement setup.

## Checking the data before investigating

I grouped events by the computer and the format Splunk assigned to each record. In Splunk, `index` tells me where data was stored. `source` names its origin. `sourcetype` tells Splunk how to interpret it. My first search asked what I actually had to work with.

```spl
index=main
| stats count BY host sourcetype
```

![E01 · Five source types and their counts in the original index](../records/original/exhibits/1-sources.png)

The seven-day search ending on 16 May at 07:01:12 showed **11,994 records**. I counted 429 Application, 2,429 Security, 640 System, 12 XML Application and 8,484 XML Sysmon records. Security events were present. I still had to check which audit events the guest recorded.

**The first search mistake.** I lost time because the Windows channel name appeared in `source` while the XML format had a different `sourcetype`. Using the same string for both fields could hide records I already had. The first project notes also report that several exercises expected a domain controller I did not have. I retained the observed process activity and left individual outcomes unresolved.

I then read the XML in the Sysmon channel. The field between the `EventID` tags tells me the kind of event. The later window ended at 07:11:01. It contained **8,558** Sysmon events. The two screenshots have different end times. Subtracting their counts cannot establish a forwarding error.

```spl
index=main source="WinEventLog:Microsoft-Windows-Sysmon/Operational"
| rex field=_raw "<EventID>(?<EventCode>\d+)</EventID>"
| stats count BY EventCode
| sort - count
```

![E02 · Process creation leads the 12 visible event types. Four error events appear near the bottom.](../records/original/exhibits/2-event-mix.png)

[All twelve counts with event names](../records/original/may-event-mix.csv) · [Microsoft event definitions](https://learn.microsoft.com/en-us/windows/security/operating-system-security/sysmon/sysmon-events)

Process starts dominated the sample. ID 8, a remote thread, appeared 14 times. ID 10, process access, was absent from this table. Four ID 255 error events also deserved a look. I never established their cause. A missing row in a summary cannot tell me whether the policy excluded an event, the event never happened or the pipeline lost it.

## How to follow the first three cases

Each exercise began with a behavior I expected to see in this isolated lab. I used Atomic Red Team material and a manual PowerShell example. You can review the evidence without generating any of that activity. Read the original filter, inspect the returned columns and write down the most specific sentence those columns support. Then read what I changed. The [search notebook](../records/original/searches/README.md) keeps the later query versions separate.

[Next · Password guessing](02-password-guessing.md)
