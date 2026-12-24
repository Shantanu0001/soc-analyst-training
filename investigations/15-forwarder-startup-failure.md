# 15 · Diagnosing a rejected TLS probe and a Windows service failure

[Home](../README.md) · [Previous investigation](14-splunk-search-recovery.md) · 23 December 2026

I wanted Windows to send Sysmon events to one Ubuntu server and refuse a different server presenting the wrong certificate. I left the forwarder stopped while I tested that path.

## Why the receiver rejected a local probe

I checked the Ubuntu host identity over SSH, backed up the Windows hosts file and added a local name mapping. Windows could now reach the receiver by the name on its certificate. I decoded the Windows PEM file and compared the certificate bytes with the original DER copy. They matched. On Ubuntu the certificate passed chain, server purpose, name and IP checks. Its public key matched the deployed key.

The Windows endpoint was the only source permitted by the firewall and by Splunk’s own source rule, `acceptFrom`. I backed up the two files that controlled the receiver. My first script stopped because it expected only a section heading. The existing input also set `connection_host = ip`. I preserved that choice, checked the proposed settings and changed port 9997 from plain Splunk TCP to a TLS 1.2 receiver. The original source restriction stayed in place. The Windows client would verify the server. The receiver did not require a client certificate.

After the restart the effective configuration showed the TLS input, but the local Python test ended with `UNEXPECTED_EOF_WHILE_READING`. An OpenSSL check from the same machine also failed.

The useful clue was in the receiver log. At 13:38:29 and twice at 13:40:49 UTC, Splunk recorded a rejection of a loopback connection under `acceptFrom`. The Python check connected to loopback. Only the Windows guest was allowed. Running another client from the same place repeated the same mistake.

I kept the restriction and tested from Windows. The first Windows attempt stopped at the PowerShell execution policy before any network check. After checking the script hash and policy scopes I used a separate PowerShell process with RemoteSigned. The policy scopes were unchanged afterward.

The Windows probe negotiated TLS 1.2, validated the hostname, issuing CA and receiver certificate, and rejected a wrong hostname. The pilot preflight also rejected an unrelated CA. These were independent client tests. I checked the forwarder's effective settings separately. Its own behavior against a deliberately incorrect peer remains untested.

## What the Windows service could read

The existing local configuration already held the server name and an encrypted setting. I left those files in place. I used separate local apps for the forwarding destination and the Sysmon input. The effective output had one target and required certificate and name verification.

| Check | What I changed or kept |
|---|---|
| Windows event log | Backed up the channel permissions and added one read entry for the forwarder service. I did not add the account to the general Event Log Readers group. |
| Files | The first permissions check stopped because the parent folders passed down different rules than I expected. I inspected both service entries on each parent and restricted the lab CA and app paths to read and execute for the service. The service still had full control on parent folders. |
| Other inputs | Seven entries initially needed review. The broader review covered ten defaults, including filters, batch inputs, file change monitoring and a WMI script. The spool directory was empty. |
| Windows input | One channel, Sysmon Operational, rendered as XML and routed to `win_sysmon`. I used `current_only = 1` to avoid a historical import. Records written during downtime could therefore be absent. |

## The forwarder never reached Running

At 14:42:27 UTC I started the first pilot. The wait timed out. The cleanup message said the service was still starting. An attempted stop failed, yet the next status check showed it had already stopped.

Windows recorded Service Control Manager event **7034** at 14:43:30 UTC. The service reported exit **1067**, no process remained and the searches showed no new records in the ordinary indexes checked. The marker step had never run.

I checked the startup logs before changing the network again. They showed decryption failures. A targeted review of both service logs found access-denial evidence associated with `splunk.secret`. The file had a protected access list. The service account had no explicit read entry. The rights inherited by the surrounding folder did not settle access to that protected file.

I saved the access list and granted that account read access to the file. I left the secret itself alone. I also revised the pilot to report startup and cleanup errors separately. The access denial is the strongest lead. Changing the pilot script as well makes it difficult to isolate a single cause.

**What I would check first next time.** Test from the intended source machine. Then check what the service account can read. An administrator can pass a file check that the running service will fail.

![Receiver and service sequence](../lab/diagrams/forwarder-startup-sequence.svg)

[Effective settings and failure evidence](../records/2026-12-23/README.md) · [Next · Following one event into Splunk](16-sysmon-delivery-validation.md)
