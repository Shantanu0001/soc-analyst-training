# Checking the December delivery

[Results](README.md) · [Service timeline](../../investigations/16-sysmon-delivery-validation.md) · [Clock analysis](../../investigations/17-clock-investigation.md)

These are adapted, read-only searches for someone with access to the retained pilot data. The original operator used `latest=now` at the time. These examples restrict arrivals to 04:40–05:00 UTC on 24 December 2026. I have not rerun them with the fixed bounds. Verify time ranges, permissions and retention before interpreting any difference.

## 1 · Is this the same sample?

Start with [the two inventory searches](review.spl). The comparison point is 102 events, one host, one XML channel, 102 distinct parsed record numbers, 61210 to 61311. Check for resets or reused numbers before applying this to other dates. `index=*` here covers ordinary indexes accessible to the search user. It does not inventory internal data.

## 2 · Does the control appear anywhere?

Replace both uppercase placeholders with the private values. Use an independent flag for each string. The displayed pilot used one label per event. This version can also flag a row containing both strings.

```spl
index=* earliest=0 latest=now _index_earliest=1798087200 _index_latest=1798088400
("SENT_PLACEHOLDER" OR "CONTROL_PLACEHOLDER")
| eval sent=if(match(_raw,"SENT_PLACEHOLDER"),1,0)
| eval control=if(match(_raw,"CONTROL_PLACEHOLDER"),1,0)
| rex field=_raw "<EventID[^>]*>(?<eid>[0-9]+)</EventID>"
| rex field=_raw "<EventRecordID>(?<rid>[0-9]+)</EventRecordID>"
| rex field=_raw "<Data Name=.ProcessGuid.>(?<pguid>[^<]+)"
| rex field=_raw "<Data Name=.UtcTime.>(?<utc>[^<]+)"
| table sent control index host source sourcetype eid rid pguid utc _time _indextime
```

Compare the original Windows result locally. The sent record was a process start with record ID 61238 and payload UTC time 04:40:46.212. The private record preserves its process GUID. A matching string alone would be weaker than a matching record across both systems.

## 3 · What was collected?

```spl
index=win_sysmon earliest=0 latest=now _index_earliest=1798087200 _index_latest=1798088400
| rex field=_raw "<EventID[^>]*>(?<lab_id>[0-9]+)</EventID>"
| eval lab_id=coalesce(lab_id,"unparsed")
| stats count AS events BY lab_id
| eventstats sum(events) AS total
| eval percent=round(100*events/total,2)
| sort 0 - events
```

Compare [the seven rows](events.csv) to the ungrouped total. The most frequent event concerned registry objects. Grouping by the responsible process is a separate investigation.

## 4 · What did the timestamps show?

```spl
index=win_sysmon earliest=0 latest=now _index_earliest=1798087200 _index_latest=1798088400
| eval seconds=_indextime-_time
| stats count AS events count(seconds) AS measured min(seconds) AS minimum
    median(seconds) AS median avg(seconds) AS mean perc95(seconds) AS p95
    max(seconds) AS maximum count(eval(seconds<0)) AS negative
    count(eval(seconds < -1)) AS below_minus_one
```

Keep the sign. See [bucket counts](timing.csv). Do not adjust recorded times based on the later public-clock measurements.

## 5 · Was there license headroom on that day?

The old query used the current license day. Use the original license manager's day boundary for a historical comparison. The example assumes UTC midnight on the standalone server. A full-day result could include later activity after the original screenshot.

```spl
index=_internal source=*license_usage.log type=Usage earliest=1798070400 latest=1798156800
| eval destination=coalesce(idx,"unassigned")
| stats sum(b) AS bytes BY destination
| addcoltotals labelfield=destination label=TOTAL
| eval MiB=round(bytes/1048576,3), quota_percent=round(100*bytes/524288000,4)
```

The morning snapshot gave 114,382 bytes. No matching usage rows means the search found none. Check internal log retention before treating an empty result as zero.
