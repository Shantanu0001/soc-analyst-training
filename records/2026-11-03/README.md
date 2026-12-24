# 3 November 2026 · Establish the baseline

The analyst VM initially failed to reach the server. [Correcting the guest network](../../investigations/12-network-repair-and-splunk-upgrade.md) made service testing meaningful. An upgrade and configuration repairs left Splunk running with KV Store ready. A search still failed with a licensing error.

![Splunk search job showing the original license error](search-blocked.png)

The screenshot records the job error. Its search text also lacks the leading pipe used for a generating `tstats` command. Later tests used corrected syntax and explicit bounds. The separate license page and the November ordinary-index test also supported the restriction.

Windows recorded 3,203 events in the pre-change sample. I saved the baseline, loaded the custom policy and exercised nine event IDs. [Read the test matrix](../../investigations/13-sysmon-process-access.md). Collection stayed local.

[Checkpoint history](../README.md)
