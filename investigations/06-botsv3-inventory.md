# 06 · Finding my way around a new dataset

[Contents](../README.md) · [Previous](05-thehive-handover.md) · [Original evidence](../records/original/README.md)

**Project 2 · Splunk Boss of the SOC v3 · Steps 1 and 2**

I loaded Splunk's [BOTSv3 training dataset](https://github.com/splunk/botsv3) into a separate index called `botsv3`. I chose v3 for its mix of cloud, Windows and network data. My early note claiming v1 was incompatible with Splunk 10.x lacked a test, so I withdrew it. The fictional company is Frothly. In this exercise I was looking at someone else's historical records. I had to discover what each source could tell me before following a lead.

The saved Splunk search bounds show 27 May 2026. The records refer to activity years earlier. The packet exercises in the next part have their own dates. I have kept the original project order without pretending those dates form a daily training diary.

## Why I kept two different totals

| Search | Displayed upper bound on 27 May | Events shown | What the table shows |
|---|---|---:|---|
| E15 · Sourcetypes | 04:18:21 | 1,944,092 | 107 groups |
| E14 · Hosts | 04:21:23 | 2,083,056 | Top 20 hosts |

The totals differ by 138,964. The archive says ingestion was still running. That could explain a change three minutes apart. I cannot establish it from two screenshots. In December a wide search again reported 1,944,092, while the index administration screen showed a different approximate value. [How I checked in December](../records/2026-12-22/search.md).

![E15 · The first page of the sourcetype inventory. The counts describe this search.](../records/original/exhibits/15-inventory.png)

## What I could investigate

The first table included syslog (283,976), IP Stream (227,872), Osquery results (219,997), DNS (218,456) and Windows Security (46,469). Network events gave me a place to start on HTTP and DNS. Security events could help test a logon claim. CloudTrail could identify requests made to AWS.

The top host counts were 382,718, 247,791 and 240,882. A collector can be busy because it represents several sources. I would group each host by sourcetype before treating the label as the computer responsible for an action.

**An extraction problem.** In E28 a `fieldsummary` over 97,448 VPC flow records returned 11 fields. The view exposed mostly metadata. I could see that records existed, but the traffic fields I wanted were missing from the table. Before investigating a connection I would inspect a raw sample privately and check the installed add-ons. I did not record the full add-on inventory.

**Follow along.** With authorized access to a historical copy, choose the full data period, wait for ingestion to settle and use the [inventory searches](../records/original/searches/bots.md). Save both job bounds and an ungrouped total. This proposed check counts missing fields before grouping can hide them.

```spl
index=botsv3 earliest=1 latest=now
| stats count AS events count(host) AS with_host count(sourcetype) AS with_type
```

I did not work through every BOTSv3 question or investigate every source in the inventory. My first leads came from failed web requests, long DNS names and traffic volume.

[Next · Web, DNS and transfers](07-web-dns-and-transfers.md)
