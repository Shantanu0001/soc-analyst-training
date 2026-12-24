# 5 November 2026 · Investigate the endpoint

The follow-up sample contained 3,941 records and 4.531 MiB of serialized XML. The circular file occupied 13.07 MiB of its 64 MiB maximum and held 10,806 records across its retention period.

The first sample contained one remote thread. A later investigation found a second example. Both targets could be matched to process creation by GUID. An initial access review and two refreshes yielded different totals as new events arrived. The last set accounted for all 282 masks.

[Read the process analysis](../../investigations/13-sysmon-process-access.md) for evidence, alternative explanations and limitations. Splunk internal searches worked while ordinary data search remained blocked. No replacement endpoint traffic was demonstrated.

[Checkpoint history](../README.md)
