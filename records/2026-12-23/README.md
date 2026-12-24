# 23 December · What changed on each machine

[Chapter 15](../../investigations/15-forwarder-startup-failure.md) · [Receiver preparation](../2026-12-22/forwarding.md) · [Both pilot attempts](../2026-12-24/README.md) · [Integrity manifest](SHA256SUMS.txt)

## Ubuntu receiver

The server certificate covered the lab hostname and address and was valid from 22 December 2026 to 22 December 2027 UTC. Its deployment bundle matched the staged one. I verified chain, purpose and name, matched the certificate and key public components and confirmed service read access. The receiver directory was mode 0750 and the bundle 0640 with the service group. Ubuntu reported active NTP.

I backed up both effective input files. The launcher file defined the listener. The system-local file restricted the source. A first proposal failed because it missed the existing host setting. I retained that setting on the second attempt. The Windows forwarder was stopped, and I found no established receiver sessions at the check.

| Check | Recorded value or outcome |
|---|---|
| Receiver | `[splunktcp-ssl:9997]`, enabled, connection host from IP, TLS 1.2, dedicated server certificate |
| Client certificate | Not required. Sender checks receiver identity. The source restrictions do not authenticate a client certificate. |
| Sender restriction | Existing `acceptFrom` and firewall allow rule selected the Windows source. |
| Server log, UTC | Old listener stopping at 13:38:01.035. SSL acceptor at 13:38:17.750. Three loopback rejections followed. |
| Correct test location | Windows resolved the name, matched the CA in two file formats, accepted the expected identity and rejected a different name. A later pilot probe rejected a different trust anchor. |

I kept the signing key and receiver key off the Windows VM. A successful port check only established reachability. The first local EOF error illustrated why a client outside the permitted source also makes a poor certificate test.

## Windows endpoint

The previous system-local settings already included a server name and protected value. The initial output check found default stanzas, no configured target. A separate forwarding app selected one TLS group. Its effective settings enabled `useSSL`, `sslVerifyServerCert` and `sslVerifyServerName` and selected TLS 1.2, the intended peer on 9997 and the lab CA. A global warning in a different scope still merits independent review.

The new app contained this input.

```ini
[WinEventLog://Microsoft-Windows-Sysmon/Operational]
disabled = 0
renderXml = true
current_only = 1
index = win_sysmon
```

The service remained manual under its virtual identity. I preserved the original channel security and added one direct read entry. The first file permission preflight stopped on an unexpected parent layout. The revised check accounted for two service entries on each of four parent directories. The service received read and execute access on seven protected paths. Its broader control on ancestors remained a limitation. I checked the input app against the protected forwarding app.

### Why seven entries became ten

The first filter flagged two blacklist entries, three batch entries, one script and one file-change entry. The wider inventory also showed search telemetry and a tracker targeted at internal indexes and one disabled file-change stanza. The spool had zero files during the check. This inventory cannot guarantee what later defaults or files will generate.

### Failure and narrow repair

The initial destination count was zero. The first run began at 14:42:27 UTC. At 14:43:18 the script still reported a pending start. The service terminated at 14:43:30 with exit 1067. A separate check confirmed no running process. The two service logs both showed problems reading a protected secret and the service log showed decryption errors. The Windows log recorded event 7034.

After saving the file permissions I granted the service read access on that file alone. The reported owner, group, size and timestamps were preserved. I left the protected value intact. A later test also changed the pilot's waiting and cleanup logic. [Chapter 16](../../investigations/16-sysmon-delivery-validation.md) records the evidence for recovery and its limits.

The original Windows and Ubuntu console material stays in the private records. This page contains selected values for review. It is not a portable installation file.
