# Changes to the lab

[Home](README.md) · [Evidence by date](records/README.md)

## 2026-12-24

- Restored the original projects to the beginning of the reader, reviewed all 47 earlier exhibits and separated proposed searches. Corrected the January exercise attribution. [Review record](records/original/corrections.md).

- Matched the process marker in Windows and Splunk after a short retry. Recorded the service exit, event mix, usage and timestamp uncertainty. [Read the outcome](investigations/16-sysmon-delivery-validation.md).
- Reorganized the case studies and field notes into seventeen chapters. Kept setup procedures in `lab/` and dated measurements in `records/`. Links in older public documentation have moved. [Earlier tree and checksums](https://github.com/Shantanu0001/soc-analyst-training/tree/103182f0aac09407eba9acf11f371f26075db59c).

## 2026-12-23

- Stopped the original release when the public README changed. Rebuilt on the updated parent and replaced four previews that would not render with static SVGs. [PR 1](https://github.com/Shantanu0001/soc-analyst-training/pull/1) merged two commits into a 44-file baseline covering work through 22 December. The local branch and recovery tag were checked against the merge. Earlier public history remains accessible.
- Verified name resolution, enabled the TLS receiver, tested it from Windows and limited the Sysmon input. The service failed to start. Saved the permissions and granted the service read access to its protected secret. [Read the failure analysis](investigations/15-forwarder-startup-failure.md).

## 2026-12-22

- Confirmed historical search recovery with explicit time bounds. Preserved the zero-result control.
- Reconciled reboot events with four Sysmon errors. Measured retained XML volume over two windows.
- Confirmed TCP access from Windows and reviewed the narrower firewall rule. Created a dedicated index and installed a stopped, manual forwarder.
- Staged the receiver bundle and transferred the public CA. Documented the [remaining verification](lab/runbooks/sysmon-forwarding.md).

## 2026-11-09

- Confirmed the email recipient restriction after restart and documented the outstanding search issue.
- Corrected an apparent empty event log by repeating the check with sufficient channel access.

## 2026-11-05

- Correlated two remote threads with scheduled processes. Accounted for 282 process access events in a final sample.

## 2026-11-03

- Documented the network repair, SIEM recovery precautions, upgrade and Windows event tests.

## 2026-11-01

- Preserved the earlier work with checksums. Reviewed the limits of the historical findings before preparing [case summaries](investigations/01-first-windows-lab.md).

## Before the rebuild

The earliest preserved Git commit is dated 16 May 2026. The first lab covered Windows process activity and TheHive. A separate project explored BOTSv3 and two packet captures. October license warnings affected the later investigation. [Read the original questions and the evidence gaps](investigations/01-first-windows-lab.md).
