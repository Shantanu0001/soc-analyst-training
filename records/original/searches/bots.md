# BOTSv3 · the eleven steps and follow-up searches

[Notebook](README.md) · [Exhibits](../README.md)

The exhibit codes identify the result a search was intended to explain. I have separated the proposed searches. Replace the three uppercase placeholders locally using the authorized exercise data. Inspect source field names, case and time range. The historical classifier is retained for critique. The untested DNS refinement was to exclude reverse lookup names ending in `.arpa`.

## 1 · Sourcetypes · E15

```spl
index=botsv3 earliest=0
| stats count by sourcetype
| sort -count
```

## 2 · Hosts · E14

```spl
index=botsv3 earliest=0
| stats count by host
| sort -count
| head 20
```

## 2b · Host roles · proposed

```spl
index=botsv3 earliest=0
| stats count by host sourcetype
| sort host -count
```

## 3 · HTTP requesters · E16

```spl
index=botsv3 earliest=0 sourcetype=stream:http
| stats count by src_ip
| sort -count
| head 20
```

## 4 · Missing paths · E17 and E25

```spl
index=botsv3 earliest=0 sourcetype=stream:http status=404
| stats count by dest_ip, uri_path
| sort -count
```

## 4b · Requesters per PHP path · proposed

```spl
index=botsv3 earliest=0 sourcetype=stream:http dest_ip="WEB_DESTINATION" (uri_path="*.php")
| stats count dc(uri_path) AS paths values(status) AS statuses by src_ip
| sort -count
```

## 5 · DNS rankings · E18

```spl
index=botsv3 earliest=0 sourcetype=stream:dns
| stats count by query
| sort -count
| head 30
```

## 5b · Long names · E19

```spl
index=botsv3 earliest=0 sourcetype=stream:dns
| eval query_length=len(query)
| where query_length > 40
| stats count by query, query_length
| sort -query_length
| head 20
```

## 6 · TCP volume · E20

```spl
index=botsv3 earliest=0 sourcetype=stream:tcp
| stats sum(bytes_out) as total_out by src_ip, dest_ip
| eval total_mb=round(total_out/1024/1024,2)
| where total_mb > 1
| sort -total_mb
| head 10
| table src_ip dest_ip total_mb
```

## 6b · HTTP volume · E21

```spl
index=botsv3 earliest=0 sourcetype=stream:http
| stats sum(bytes_out) as total_bytes by src_ip, dest_ip
| eval total_mb=round(total_bytes/1024/1024,2)
| sort -total_mb
| head 10
```

## 6c · Direction and content · proposed

```spl
index=botsv3 earliest=0 sourcetype=stream:http dest_ip="TRANSFER_DESTINATION"
| stats count sum(bytes_in) AS bytes_in sum(bytes_out) AS bytes_out by uri_path http_user_agent
| sort -bytes_in
```

## 7 · CloudTrail inventory · E22 and E26

```spl
index=botsv3 earliest=0 sourcetype=aws:cloudtrail
| stats count by eventName
| sort -count
| head 20
```

## 8 · IAM calls · E23

```spl
index=botsv3 earliest=0 sourcetype=aws:cloudtrail
| search eventName IN ("CreateUser","AttachUserPolicy","CreateAccessKey",
                       "PutUserPolicy","AddUserToGroup")
| table _time userIdentity.userName eventName sourceIPAddress
| sort _time
```

## 8b · Target and errors · proposed

```spl
index=botsv3 earliest=0 sourcetype=aws:cloudtrail
  eventName IN ("CreateUser","AttachUserPolicy","CreateAccessKey","PutUserPolicy","AddUserToGroup")
| table _time eventName userIdentity.type userIdentity.userName userIdentity.accessKeyId
        requestParameters.userName sourceIPAddress userAgent errorCode
| sort _time
```

## 9 · Failure groups · E24

```spl
index=botsv3 earliest=0 sourcetype=WinEventLog:Security EventCode=4625
| stats count by Account_Name, Source_Network_Address
| sort -count
```

## 10 · Successful logons · E27

```spl
index=botsv3 earliest=0 sourcetype=WinEventLog:Security EventCode=4624
| stats count by Account_Name, Logon_Type, Source_Network_Address
| sort -count
| head 10
```

## 10b · Account timeline · proposed

```spl
index=botsv3 earliest=0 sourcetype=WinEventLog:Security (EventCode=4624 OR EventCode=4625) Account_Name="ACCOUNT_UNDER_REVIEW"
| table _time host EventCode Logon_Type Source_Network_Address
| sort _time
```

## 11 · Original labels · E29, retired

```spl
index=botsv3 earliest=0
| eval attack_phase=case(
    sourcetype="stream:http" AND status=404, "1-Reconnaissance",
    sourcetype="stream:http" AND method="POST", "2-Exploitation attempt",
    sourcetype="WinEventLog:Security" AND EventCode=4625, "3-Brute force",
    sourcetype="WinEventLog:Security" AND EventCode=4624, "4-Successful login",
    sourcetype="aws:cloudtrail" AND eventName="CreateUser", "5-Persistence",
    true(), "Other")
| where attack_phase != "Other"
| stats count by attack_phase
| sort attack_phase
```
