# Infrastructure and trust boundaries

[Portfolio](../README.md) · [Baseline repairs](../docs/field-notes/platform.md) · [Pilot runbook](runbooks/pilot.md)

## What was operating on 22 December

| Component | Observed role | Boundary |
|---|---|---|
| Windows host and VMware Workstation Pro | Host for the three training guests | Host allocations and snapshot overhead need a new inventory. |
| Kali Purple | Analyst workstation with host-only and NAT adapters | Management via an SSH tunnel. No packet visibility assumption across other virtual ports. |
| Ubuntu Server 22.04.5 LTS | Standalone Splunk 10.2.9, Free license group | November inventory recorded 4 vCPU and roughly 3.8 GiB RAM. December root filesystem reported 77G total, 32G used and 42G available. |
| Windows 11 Pro guest | Local Sysmon and staged Universal Forwarder | Channel enabled. Pilot service manual and stopped. |

```mermaid
flowchart TD
    A["Host-only segment"] --- B["Analyst guest"]
    B -->|"NAT adapter · SSH"| C["Ubuntu SSH"]
    C -->|"Loopback tunnel"| D["Splunk Web"]
    E["Windows guest"] -->|"NAT adapter · TCP test"| F["UFW"]
    F -->|"One source allowed"| G["Receiver 9997"]
    H["Other lab guests"] -. "Denied by policy" .-> F
    D --> I["Search and index administration"]
```

The denied path refers to TCP 9997. It describes the December firewall policy. A fresh negative connection test from another guest is outstanding. NAT permits communication and outbound access. It provides no proof of segmentation.

## Reconcile listening sockets and firewall policy

Incoming traffic defaulted to deny, outgoing traffic to allow and forwarding was disabled in the displayed UFW policy. The table records the IPv4 observations. An allowed port still needs a listening service. An all-interface bind still needs an allowed path.

| TCP | Purpose | Last evidence |
|---|---|---|
| 22 | SSH management and file transfer | Subnet rule. Windows SCP succeeded. Review whether a narrower source is practical. |
| 5601 | Earlier web tooling | Subnet rule persisted. Confirm owner and need before removing it. The filtered socket list cannot prove absence. |
| 9997 | Splunk receiver | One Windows source permitted. TCP test passed. Plain input still configured. |
| 8000 | Splunk Web | Listening, no inbound allow rule in the December list. Web loaded over the local tunnel. |
| 8089, 8191, 5432 | Management, KV Store and database | Listening, no corresponding inbound allow rules in that list. |

The November 3 reachability check predated the narrower receiver rule. It cannot validate the December source restriction. Earlier notes disagreed about port 8000. The later November and December command output takes precedence.

## Remaining operational risks

- Preserve a verified backup on a separate failure domain and perform an isolated restore. The earlier tar comparison establishes readable content only.
- Investigate the separate management CLI hostname verification warning. Record the presented certificate and expected identity independently of data forwarding.
- Retest startup loss, volume and clock alignment. Inventory storage headroom for new index growth.
- Reassess software advisories and package support at the next maintenance window. The versions here describe the lab session.

[Read-only endpoint measurement](validation/Measure-Sysmon.ps1) · [Policy reference](validation/Sysmon-SOC-Lab-v1.xml) · [Check policy provenance](../docs/field-notes/endpoint-triage.md)
