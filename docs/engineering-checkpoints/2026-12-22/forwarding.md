# Staging the forwarder and receiver trust

[December checkpoint](README.md) · [Pilot acceptance plan](../../../00-infrastructure/runbooks/pilot.md)

## 1 · Establish a clean destination

I separated new Windows telemetry from older events in `main` and the BOTSv3 exercise. Manage Indexes showed `win_sysmon` active, event type, search app, 1 MB current allocation, 5 GB maximum and zero events. A storage limit cannot enforce a daily ingest allowance.

![Dedicated index shown in the last row with zero events](evidence/04-destination.webp)

The endpoint reached TCP 9997. On Ubuntu, the effective input was `[splunktcp://9997]` from the launcher app. A session check found no established sender at that instant. Default SSL options included TLS 1.2. Those options alone establish no encryption on the active listener.

## 2 · Verify the Windows installation

I retrieved the 64-bit 10.2.11 installer, build `3888ceec1c1c`, and the vendor SHA-512 sidecar. The installer measured 152,084,480 bytes. I extracted the 128 hexadecimal characters and compared them against `Get-FileHash`. The digest matched. Authenticode independently reported a valid signature from Splunk LLC issued through DigiCert. I stopped short of automatically starting the service so the destination and event scope could be checked first.

![Blank optional deployment server page in setup](evidence/05-deployment-server.webp)

The deployment server distributes configuration. The receiver accepts events. This standalone lab had no deployment server to enter. The setup screen documents the choice point. The post-install inspection provides the stronger evidence of the resulting state.

| Check | Result |
|---|---|
| Installer return and binary version | Exit code 0. CLI reported 10.2.11, build as above. |
| Service | `SplunkForwarder` stopped, manual start, virtual identity `NT SERVICE\SplunkForwarder` |
| Effective outputs | Only the default `[tcpout]` heading matched the destination check. No target or default group appeared. |
| Effective inputs | No Windows event input stanza matched the check. |
| Channel access | The Sysmon channel allowed read for Event Log Readers. The direct group listing printed no members. Effective service access is still untested. |

The operator session could read the channel. Test with the actual service identity before changing permissions. Scope access narrowly and record any grant. Avoid changing the service to a broad administrative identity as a shortcut.

## 3 · Issue a server certificate and stage its trust anchor

The design calls for the sender to authenticate the receiver. No client certificate was issued. The guest's short-name lookup failed with `ERROR_INVALID_NAME`. An offline SAN check does not fix name resolution. Establish a stable, resolvable identity supported by the forwarder's verification behavior before enabling traffic.

```mermaid
flowchart TD
    A["Private signing area"] -->|"Signs"| B["Receiver certificate"]
    A -->|"Export public CA"| C["DER transfer"]
    B --> D["Certificate + leaf key + CA"]
    D --> E["Restricted receiver file"]
    C -->|"Verify SHA-256"| F["Windows CA in PEM format"]
    E -. "Pending" .-> G["TLS listener"]
    F -. "Pending" .-> H["Forwarder trust check"]
    H -. "Verify peer" .-> G
```

| Control | Recorded operation | Result and limit |
|---|---|---|
| Issuance | OpenSSL 3.0.2. RSA 3072 with SHA-256. Encrypted CA key, critical CA constraints with path length zero, signing and CRL usage. | CA valid 22 Dec 2026 09:33:00 to 21 Dec 2031 09:33:00 UTC. |
| Receiver identity | Non-CA leaf, digital signature and key encipherment, server authentication purpose, DNS and IPv4 subject alternative names. | Valid 22 Dec 2026 09:33:48 to 22 Dec 2027 09:33:48 UTC. Record a renewal owner before enabling the pilot. |
| Offline validation | Checked the CA chain, SSL server purpose, expected hostname and IP separately with OpenSSL. | All three checks returned OK. No live handshake was attempted. |
| Key custody | Root-only signing folders at 0700. Five source files at 0600. The receiver key was created without a passphrase. | The combined PEM contains a private key. Only the public CA leaves the server. Keep signing material separate from routine service access. |
| Deployment | Concatenated leaf, leaf key and CA. Compared with source, installed under the service authentication directory and compared again. | 5,534 bytes. Directory 0750, file 0640, owner root, service group. The service user read the public fields with OpenSSL. |
| Transfer | Exported only the public CA as DER. Compared the SSH ED25519 host key shown by the client with the server console. Copied via SCP. | Source and destination DER were 1,047 bytes. Windows SHA-256 matched the CA fingerprint recorded on Ubuntu. |
| Conversion | Encoded the DER certificate using `certutil.exe -encode` into the forwarder's own authentication directory. | `ca.pem` measured 1,496 bytes. The PEM still needs a decoded-byte check. No system-wide trust installation was recorded. |

**Stopping point** · The service could read the staged receiver file and Windows held the public CA. The last observed input remained plain Splunk TCP. A successful TCP test and a valid certificate on disk cannot prove TLS or event delivery. [Continue here](../../../00-infrastructure/runbooks/pilot.md).
