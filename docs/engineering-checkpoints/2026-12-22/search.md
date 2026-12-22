# Why a successful search returned zero

[December checkpoint](README.md) · [Evidence register](evidence/README.md)

## Test the service, then the search

The initial browser failure had several possible causes. On Ubuntu, the service was running, TCP 8000 was listening and the configuration check printed no diagnostics. The licensing page subsequently loaded through a loopback SSH tunnel. A working browser established access. Querying a regular index was the separate test of search availability.

1. I compared the licensing page, retained quota messages and the on-disk summaries. The page showed Free, a 500 MB daily allowance, 0 MB used at capture, zero active warnings and four historical overages. The configured pool size was 524,288,000 bytes, exactly 500 MiB.
2. I ran [the internal summary query](queries/license-warnings.spl). It returned two December rows. Older entries were available from the November screenshot and local log. Searches of internal records alone had worked during the restriction.
3. I ran `| tstats count WHERE index=botsv3` with **Last 24 hours**. The job completed with one statistical row containing zero. The dataset is historical.
4. I ran [the index inventory](queries/index-history.spl) with explicit bounds from epoch second 1 to now. The event dates below explain the zero. The inventory establishes that ordinary indexes were searchable in this session.

![Two nonempty index rows in the wide-range search](evidence/03-historical-search.webp)

| Index | Count | Earliest displayed | Latest displayed |
|---|---:|---|---|
| main | 3,018,028 | 2024-06-16 19:53:44 | 2026-10-28 16:33:33 |
| botsv3 | 1,944,092 | 2018-08-20 04:00:03 | 2019-09-19 18:10:50 |

Times in the table follow the Splunk display. The screenshot does not specify the search user's time zone. Manage Indexes separately showed about 2.03M BOTSv3 events. The difference remains open. Before claiming dataset completeness, reconcile the summary with an index-specific count under identical bounds, permissions and time of capture. Neither interface establishes successful new Windows ingestion.

## Reconstruct the warning timeline

| Server record, UTC | Warning count | Evidence |
|---|---:|---|
| 20, 25, 27 and 28 October | 1 → 2 → 3 → 4 | One trial message and three Free messages. The last overage epoch was 1793145600. |
| 3, 5 and 9 November | 4 | Server summaries reported a 30-day window. The 9 November rollover showed zero bytes. |
| 18 December 05:30:28 and 22 December 07:22:28 | 0 | Both summaries show `winsz=30` and blank `lastwarn`. Both corresponding rollover rows show zero bytes. |

The older Windows 10 source dominated the prior usage report, particularly Sysmon in `main`. The 28 October rollover reported 534,176,343 bytes against 524,288,000. The December readings are consistent with old warnings aging out. No manual reset was recorded. The gap between observations prevents assigning an exact recovery date. The original estimate based on fourteen days was unreliable.

## Repeat without changing the server

Run on the SIEM. Keep raw output on the server. License messages and logs may include peer identifiers.

```bash
sudo -u splunk /opt/splunk/bin/splunk status
sudo -u splunk /opt/splunk/bin/splunk btool check
sudo -u splunk /opt/splunk/bin/splunk list licenser-messages
sudo grep -aE 'type=(RolloverSummary|SlaveWarnSummary)' /opt/splunk/var/log/splunk/license_usage.log | tail -n 12
```

Plain grep reported a binary match and stopped early. Using `-a` for the targeted summaries avoids treating June rows as the newest evidence. These server logs use month-day-year. Check rotated files privately if the required interval is absent. The server's default input routed the license log directory into `_internal`. The more specific usage-summary monitor used `_telemetry`.

For future checks, rerun the historical search after verifying its time range. A new deployment can have different counts. A failed job, a valid job with zero matches and a valid job with older hits require different follow-up.
