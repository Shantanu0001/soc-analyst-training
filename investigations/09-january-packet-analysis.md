# 09 · From a network alert to a Windows computer

[Contents](../README.md) · [Previous](08-cloud-and-logons.md) · [Original evidence](../records/original/README.md)

**Packet investigation 1 · 31 January exercise · Traffic from 27 January 2026**

The exercise asked me to identify the Windows client and the associated user from a packet capture. I worked from a supplied network lead, using Zeek on Ubuntu to make connection and protocol tables, then TShark to check individual packet fields. I did not install these clients in my own VMware lab.

**Correction to the original report.** I had called this a NetSupport alert. The publisher's [Lumma in the room-ah exercise](https://www.malware-traffic-analysis.net/2026/01/31/index.html) describes a Lumma Stealer fingerprinting alert over TCP 80. The filename, network context and address match my saved work. The publisher supplied the classification. My analysis associates a client with the traffic. I do not have a hash of the exact capture or independent host evidence establishing the malware family.

## Working from the network inward

![E30 · The extracted Zeek log inventory, with file sizes and May file times](../records/original/exhibits/30-jan-logs.png)

1. **Find the client.** I used the responder field in `conn.log` to trace the alert address to an internal originator. I saw sessions on TCP 80 and 443. Zeek labeled some `http` and others `ssl`. I did not check the corresponding TLS records in this exercise.
2. **Check the name.** I found a matching answer in `dns.log` for that client. DNS associates a name and address at that time. The top-level domain alone tells me little about intent.
3. **Find a user and host lead.** Kerberos records contained an account and host-related service names. The first relevant authentication was around 23:04:24 UTC. A DNS query followed around 23:05:36, roughly 72 seconds later. Sort on the numeric timestamp before reasoning about order.
4. **Check the link layer.** I extracted IP and Ethernet sources from ten packets. Nine had one MAC. The outlier showed two source IP fields and the gateway MAC. An outer packet quoting an inner IP header could explain it. I would inspect that frame before treating it as a second endpoint.
5. **Check the directory response.** I used TShark's field catalogue to locate the Windows account-management protocol (SAMR) full-name field. I saw the same name five times. The responses came from a common source. I still need the matching request or account field and a second source to tie it to the login.

![Comparison of the January and February capture timelines](../lab/diagrams/packet-timelines.svg)

## What I would send to the responder

**Likely endpoint identified within this capture.** The combination of client address, matching DNS answer and consistent Ethernet source supports one workstation. The observed account is a lead. The person using the machine is unconfirmed. I would validate the address lease at capture time, map the device to an owner, preserve endpoint evidence and check for the same destination elsewhere before recommending scope or containment.

The original address, machine name, account and reported full name remain with the restricted exhibits. The [offline packet worksheet](../records/original/packet-review.md) describes how to repeat the analysis on an authorized copy. My screenshots show May file listings, while January is the packet and exercise context.

[Next · February packet investigation](10-february-packet-analysis.md)
