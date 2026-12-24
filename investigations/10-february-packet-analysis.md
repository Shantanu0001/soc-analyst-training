# 10 · Why port 443 sent me back to the packets

[Contents](../README.md) · [Previous](09-january-packet-analysis.md) · [Original evidence](../records/original/README.md)

**Packet investigation 2 · Easy As 123 · 28 February 2026**

The [second exercise](https://www.malware-traffic-analysis.net/2026/02/28/index.html) supplied a NetSupport alert. When I looked up the destination in Zeek, I saw `http` in the service column beside port 443. I wanted to know whether I was looking at an analyzer error, an incomplete capture or readable HTTP on a port commonly used for TLS.

![E37 · The February exercise generated separate logs for connections, HTTP, TLS and Windows protocols](../records/original/exhibits/37-feb-logs.png)

## Seven checks

| Step | What I checked | What I learned |
|---|---|---|
| 1 | Connection record | One displayed result linked the exercise client to TCP 443. Zeek identified HTTP. |
| 2 | TLS log and a positive control | A search for the selected address returned nothing. Five example sessions to other addresses showed Zeek had logged TLS elsewhere. This reduced one explanation for the empty result. |
| 3 | DNS answer | The queried name resolved to the flagged responder. I would confirm the client, time and answer lifetime before applying it to other flows. |
| 4 | Kerberos | A principal and workstation name gave me a login lead. Blank fields in later Kerberos rows do not describe the suspected remote-control conversation. |
| 5 | Ethernet source | The ten displayed rows agreed. I did not check the whole capture. |
| 6 | DCE/RPC and SAMR | I found a domain lookup and single-user operations. The returned name in frame 339 still needs a matching request. |
| 7 | Reassembled TCP stream | I found readable HTTP requests and a successful HTTP response. The next screen continued the same exchange. |

## The order changed my assessment

At about **19:55:23.05 UTC**, Kerberos activity began. At **19:55:23.23**, the account lookup started. The first displayed connection to the alert address followed at **19:55:51.37**. The RPC activity began about 28 seconds earlier. One operation listed domains available on a server. That is different from listing all users in a domain. A routine logon fits the sequence. I withdrew the earlier claim of domain-wide account reconnaissance.

## What settled the protocol question

Looking at packets separately made the text hard to follow. Reassembling the selected TCP conversation preserved the order in each direction. I could read a POST request and the response line and headers below. The body also contained opaque data. The headers establish HTTP framing in the captured stream. They cannot tell me that every part of the application data was readable.

![E46 · The response in the selected stream includes HTTP 200 and a NetSupport Gateway server label](../records/original/exhibits/46-response.png)

**Decision.** Treat the remote-support activity as a priority for an authorization check. I would ask the endpoint owner whether this software and destination were approved. I would check the initiating program, installation history, other endpoints contacting the destination and any activity after contact. Product strings can be copied. A legitimate remote-support tool can also be misused. The packet evidence alone cannot resolve the operator's intent.

[Offline packet worksheet](../records/original/packet-review.md) · [Evidence register for both captures](../records/original/README.md)

[Next · Preserving the original work](11-preserving-the-original-work.md)
