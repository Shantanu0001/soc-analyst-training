# Infrastructure and trust boundaries

[Portfolio](../README.md) · [Baseline repairs](../investigations/12-network-repair-and-splunk-upgrade.md) · [Pilot runbook](runbooks/sysmon-forwarding.md)

## The last test, 24 December 2026

The pilot used the Windows 11 guest, an Ubuntu Splunk server and a Kali Purple analyst workstation. The server used Splunk Enterprise 10.2.9 with a Free license. The endpoint used Universal Forwarder 10.2.11. The XML schema reported by Sysmon was 4.91. I stopped the forwarder after the test and left its startup type set to Manual.

![Deployment diagram of the Windows forwarding path and the Kali management path](diagrams/sysmon-data-flow.svg)

[Why the initial connections failed](../investigations/15-forwarder-startup-failure.md) · [What reached Splunk](../investigations/16-sysmon-delivery-validation.md)

## Network inventory on 22 December

The historical table and diagram below predate the switch to a TLS receiver on 23 December. Port 9997 stayed the same.

| Component | Observed role | Boundary |
|---|---|---|
| Windows host and VMware Workstation Pro | Host for the three training guests | Host allocations and snapshot overhead need a new inventory. |
| Kali Purple | Analyst workstation with host-only and NAT adapters | Management via an SSH tunnel. No packet visibility assumption across other virtual ports. |
| Ubuntu Server 22.04.5 LTS | Standalone Splunk 10.2.9, Free license group | November inventory recorded 4 vCPU and roughly 3.8 GiB RAM. December root filesystem reported 77G total, 32G used and 42G available. |
| Windows 11 Pro guest | Local Sysmon and staged Universal Forwarder | Channel enabled. Pilot service manual and stopped. |

![Kali used SSH to reach Splunk Web. UFW allowed the Windows guest to reach TCP 9997. A denial test remains open.](diagrams/network-access.svg)

The denied path refers to TCP 9997. It describes the December firewall policy. A fresh negative connection test from another guest is outstanding. NAT permits communication and outbound access. It provides no proof of segmentation.

## Listening sockets and firewall policy on 22 December

Incoming traffic defaulted to deny, outgoing traffic to allow and forwarding was disabled in the displayed UFW policy. The table records the IPv4 observations. An allowed port still needs a listening service. An all-interface bind still needs an allowed path.

| TCP | Purpose | Last evidence |
|---|---|---|
| 22 | SSH management and file transfer | Subnet rule. Windows SCP succeeded. Review whether a narrower source is practical. |
| 5601 | Earlier web tooling | Subnet rule persisted. Confirm owner and need before removing it. The filtered socket list cannot prove absence. |
| 9997 | Splunk receiver | One Windows source permitted. TCP test passed. Still plaintext on 22 December. Switched to TLS on 23 December. |
| 8000 | Splunk Web | Listening, no inbound allow rule in the December list. Web loaded over the local tunnel. |
| 8089, 8191, 5432 | Management, KV Store and database | Listening, no corresponding inbound allow rules in that list. |

The November 3 reachability check predated the narrower receiver rule. It cannot validate the December source restriction. Earlier notes disagreed about port 8000. The later November and December command output takes precedence.

## Before collecting for longer

- Test a restart and check which records are missing while the service is down. Review [collection behavior](runbooks/sysmon-forwarding.md) before changing the input.
- Test the forwarder itself against an incorrect peer in an isolated environment. Check certificate renewal ownership. Recheck permissions above the protected files.
- Compare the deployed Sysmon policy with the archived XML. Identify high-volume writers before changing filters.
- Measure a complete license day against the allowance and the more conservative 250 MB/day planning target.
- Keep a verified backup off the VM disk and perform an isolated restore. The earlier tar comparison establishes readable content only.
- Investigate the separate management CLI hostname verification warning. Record the presented certificate and expected identity independently of data forwarding.
- Retest startup loss, volume and clock alignment. Inventory storage headroom for new index growth.
- Reassess software advisories and package support at the next maintenance window. The versions here describe the lab session.

[Read-only endpoint measurement](validation/Measure-Sysmon.ps1) · [Policy reference](validation/Sysmon-SOC-Lab-v1.xml) · [Check policy provenance](../investigations/13-sysmon-process-access.md)


[Original deployment](../investigations/01-first-windows-lab.md) · [December receiver settings](../records/2026-12-23/README.md) · [Clock review](../investigations/17-clock-investigation.md)
