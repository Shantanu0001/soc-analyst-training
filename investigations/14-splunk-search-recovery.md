# 14 · Recovering historical searches in Splunk

[Home](../README.md) · [Previous investigation](13-sysmon-process-access.md) · 9 November to 22 December 2026

On 9 November I ran a Windows query that appeared to return no events. I had suppressed errors. A direct check reported access denied. With permission to read the channel, I could see **17,695 records**. My first query had hidden the permission error.

In December I had to work through a similar problem in Splunk. The browser would not load the search page. Once I could open it through the SSH tunnel, my first search of the training data still returned zero.

## Three checks for three different problems

1. **Could I reach the server?** Splunk was running and listening on port 8000. The licensing page loaded through the tunnel from Kali. That established access to the web interface.
2. **Could I search ordinary data?** In November I could still read internal logs while the license restriction blocked ordinary searches. The summaries for 18 and 22 December showed zero active warnings. I needed a result from an ordinary index to confirm recovery.
3. **Was I looking at the right dates?** My search covered the last 24 hours. The BOTSv3 exercise data came from 2018 and 2019. I widened the search and counted by index.

```spl
| tstats count WHERE index=botsv3 earliest=1 latest=now
```

The historical inventory returned **1,944,092** events in `botsv3` and **3,018,028** in `main`. The index management page showed a different estimate for BOTSv3. I left that discrepancy open. [Search results, warning history and exact inventory query](../records/2026-12-22/search.md)

![On 22 December the analyst could search two historical indexes. The new Windows index was empty and TLS was still pending.](../lab/diagrams/lab-overview.svg)

## Why I limited the first collection

I asked Windows for a day of Sysmon events. The returned records covered only 87 minutes and 50 seconds. Two driver reports described dropped events around boots. Two other errors reported write protection while the service was opening its configuration near shutdown. The first boot followed an unclean shutdown. A planned Windows upgrade explained the next restart.

The last hour contained 8,339 events. File and registry activity accounted for 6,963 of them. Repeating that hour for a day would produce about 226.5 MiB of XML. What Splunk would charge against the daily license allowance was still unknown. I chose a short test with one Windows channel.

[Boot timeline and queue counters](../records/2026-12-22/endpoint.md) · [Original measurements](../records/2026-12-22/evidence/README.md)

## Starting with an empty destination

I created `win_sysmon` so I could distinguish new events from the old Windows data. The 5 GB index limit controls storage. The Free license had a separate daily allowance of 500 MB. I checked the Windows installer signature and checksum, left the service stopped and transferred only the public certificate authority (CA) certificate to Windows.

At that point the Ubuntu receiver still accepted plain TCP. Windows could reach the port by IP address, but its short-name lookup failed. I needed to resolve the name and authenticate the receiver before sending events.

[Certificate and installation records](../records/2026-12-22/forwarding.md) · [Next · Why the first pilot failed](15-forwarder-startup-failure.md)
