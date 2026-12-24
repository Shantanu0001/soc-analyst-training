# Packet analysis worksheet

[January](../../investigations/09-january-packet-analysis.md) · [February](../../investigations/10-february-packet-analysis.md) · [Evidence register](README.md)

Use the retained observations to follow the reasoning. To repeat the checks, work on a permitted local copy of a capture in an isolated analysis environment. Keep identifiers and payloads private. The original PCAPs and generated Zeek logs were unavailable for this edition. These commands reconstruct a read-only analysis of existing evidence. I did not recover the exact original Zeek build or logging command.

## 1. Establish the scope

Record the source page, capture digest, analyst, tool versions, start and end times, time zone and visibility of the sensor. Work on a copy in a new output directory for each capture. Use the supplied alert to identify the responder locally. Never browse to an address from an exercise.

```bash
zeek --version
tshark --version
sha256sum "$CAPTURE"
capinfos "$CAPTURE"
```

Set `CAPTURE` to the absolute local filename. If protocol logs need to be regenerated, use `zeek -r "$CAPTURE"` from the empty analysis directory and record diagnostics. Inspect the log headers before selecting fields. The following examples assume default tab-separated Zeek output. The first record in the file need not be the earliest conversation.

## 2. Build a timeline

```bash
zeek-cut ts uid id.orig_h id.resp_h id.resp_p proto service < conn.log | sort -n
zeek-cut ts id.orig_h query answers < dns.log | sort -n
zeek-cut ts id.orig_h request_type client service < kerberos.log | sort -n
zeek-cut ts id.orig_h id.resp_h endpoint operation < dce_rpc.log | sort -n
```

Choose the client that contacted the responder. Compare a DNS answer for that client near the connection time. Use the connection UID to find matching protocol records where available. DNS and Kerberos usually have their own connections. Correlate those with a client and time window. Record alternate answers or another client sharing the same destination.

## 3. Challenge the apparent protocol

```bash
zeek-cut ts uid id.orig_h id.resp_h id.resp_p < ssl.log | sort -n
zeek-cut ts uid method host uri user_agent status_code < http.log | sort -n
```

The original February investigation used the TLS log and reassembled stream. The HTTP table is an additional cross-check. Verify that the same sensor saw TLS for other destinations. In Wireshark, choose the exact connection and use **Follow TCP Stream**. Inspect the two directions, the first complete request and status line, missing segments and the data visible after the headers. Stream numbers can differ across files. Re-select the conversation by endpoints and time.

## 4. Check attribution

```bash
tshark -r "$CAPTURE" -Y 'ip && eth' -T fields -e frame.number -e ip.src -e eth.src
tshark -G fields | grep -i 'samr.*full_name'
```

Keep rows with multiple IP headers separate. Count address pairs across the relevant period and inspect outliers. A routed capture might show only a gateway MAC. Record the account operation, call ID, connection, request frame, response frame and account field before using a returned full name. Check DHCP leases and any independent directory record. The original exercises left those checks open.

## 5. Write the handover

| Field | January work | February work |
|---|---|---|
| Initial lead | Publisher's Lumma alert on TCP 80 | Publisher's NetSupport alert on TCP 443 |
| Host evidence | E31–E34 | E38 and E41–E43 |
| Identity evidence | E33, E35 and E36 | E42, E44 and E45 |
| Application evidence | Zeek service labels. TLS details unexamined | E38–E40 and E46–E47, a control and two views of the same stream |
| Biggest remaining uncertainty | Correct binding of the returned name and endpoint scope | Authorization for the activity and who controlled the program |

Record who owns the follow-up and a review time. Keep evidence of absence separate from a failed query. The publisher's classification is context. No containment, external reputation enrichment or endpoint acquisition was demonstrated in these two investigations.

[Zeek log reference](https://docs.zeek.org/en/current/reference/zeekscript/log-files.html) · [Wireshark stream guide](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvFollowStreamSection.html)
