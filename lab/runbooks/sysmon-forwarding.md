# Sysmon forwarding test plan and rollback procedure

[Home](../../README.md) · [Lab setup](../README.md) · [Actual pilot results](../../investigations/16-sysmon-delivery-validation.md)

This was the plan on 22 December. The lab subsequently switched to TLS and completed one short test. Do not repeat the receiver change on the updated setup. Check which steps still apply before using this reference in an authorized lab. The service ended stopped and manual. Keep it stopped during file checks.

## 1 · Validate the conversion on Windows

Use an elevated PowerShell session. Compare the DER fingerprint with the CA certificate fingerprint displayed independently on the Ubuntu console. Record only the outcome in a public report. This local check removes the PEM envelope and compares the two forms byte for byte. It leaves the certificate stores unchanged.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $dir = Join-Path $env:ProgramFiles 'SplunkUniversalForwarder\etc\auth\soc-forwarding'
    $der = Join-Path $dir 'ca.der'
    $pem = [IO.File]::ReadAllText((Join-Path $dir 'ca.pem'))
    $pattern = '\A\s*-----BEGIN[ ]CERTIFICATE-----\s*([A-Za-z0-9+/=\s]+)-----END[ ]CERTIFICATE-----\s*\z'
    if (-not ($pem -match $pattern)) { throw 'Expected exactly one PEM certificate.' }
    $decoded = [Convert]::FromBase64String($Matches[1])
    if ([Convert]::ToBase64String($decoded) -cne [Convert]::ToBase64String([IO.File]::ReadAllBytes($der))) {
        throw 'Decoded certificate differs from DER.'
    }
    Get-FileHash -LiteralPath $der -Algorithm SHA256
    Get-Service -Name SplunkForwarder | Select-Object Name, Status, StartType
}
```

On the receiver console, use `sudo openssl x509 -in /root/soc-splunk-pki/ca.crt -noout -fingerprint -sha256`. Ignore only case and colon separators. A hash of the text PEM will differ because its representation changed. Stop on any mismatch, unresolved name, time skew or certificate validity problem.

## 2 · Prepare a reversible receiver change

- Capture the current effective receiver stanza and the file supplying it. Store a private backup of local overrides, permissions and the absence of any new files. Confirm no current clients rely on the plaintext listener. Schedule a controlled window.
- Confirm a stable receiver identity, matching SAN and trusted issuer. Verify the receiver key matches the leaf certificate privately. Inspect only public certificate fields in shared evidence.
- Consult the installed version's input specification. Plan to replace the plaintext listener with one SSL receiver on the same port. Use a restricted service-readable PEM and an explicit TLS policy. Avoid simultaneous plain and TLS listeners on the same socket. Keep the firewall limited to the designated endpoint.
- Validate merged inputs and configuration before a controlled restart. Verify the actual presented chain and peer identity from the sender network. Confirm the TLS test fails with a wrong name and with an unrelated trust anchor. A test using an independent client does not prove the forwarder enforces the same policy.

## 3 · Limit the first input

Review the effective forwarding group and server endpoint. Require trusted-chain verification and server-name verification on the forwarder. Restrict trust to the intended CA. Confirm the service identity can read the CA and channel. Keep management CLI verification as a separate task.

The pilot used this input in a dedicated local application. Check for inherited inputs and saved checkpoints first. The purpose of `current_only` is to avoid historical backfill on first activation. It can leave a collection gap. Keep original logs privately and document the cutover time. Do not pair this option with `start_from = newest`.

```ini
[WinEventLog://Microsoft-Windows-Sysmon/Operational]
disabled = 0
renderXml = true
current_only = 1
index = win_sysmon
```

Inspect effective inputs and outputs with `btool` before the first controlled start. Confirm TLS in forwarder and receiver logs and verify that the configured client refuses an incorrect peer in an isolated test. Stop on any fallback, unexpected input, trust failure or permission error.

## 4 · Prove one new event

After the pilot is running, generate a one-use marker in the lab VM.

```powershell
$marker = 'SOC-LAB-' + [guid]::NewGuid().ToString('N')
& "$env:SystemRoot\System32\cmd.exe" /d /c "echo $marker"
```

Find the marker in a recent **local Sysmon ID 1** and record its process GUID, UTC creation time and channel record ID privately. Use the exact printed marker in the following draft search.

```spl
index=win_sysmon earliest=-15m "REPLACE_WITH_EXACT_MARKER"
| table _time _indextime host source sourcetype _raw
```

Confirm the same endpoint, channel, ID, GUID and timestamp in the event XML. Investigate duplicates, wrong-index routing and unexpected latency. Search for an unused marker as a negative control. A separate restart test remains open. Compare local and indexed records across the stop and restart. Record any gap you observe. Keep raw rows out of the publication.

## 5 · Measure and decide

Run the [draft usage query](../../records/2026-12-22/queries/pilot-volume.spl) alongside the licensing page. It assumes one standalone log source and a search day aligned with the license manager. Check coverage, source duplication, totals and unassigned rows before attribution. A blank result can mean missing telemetry.

Compare all sources with the 524,288,000-byte pool. Use 250 MB/day as a conservative planning target for the lab. Record byte totals, measurement interval and timezone. Review idle and busy periods over a complete license day. Expand only with headroom and reliable collection.

**Rollback** · Stop the pilot, retain service logs and bookmarks, restore prior local files and permissions, revalidate configuration and confirm search health. Leave the forwarder stopped. Never fall back to sending telemetry in plaintext. Restore a former receiver only within the approved change plan and keep the sender disabled. Document any lost interval.

[Input specification](https://help.splunk.com/en/data-management/splunk-enterprise-admin-manual/10.2/configuration-file-reference/10.2.1-configuration-file-reference/inputs.conf) · [Output specification](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.2/configuration-file-reference/10.2.8-configuration-file-reference/outputs.conf) · [Staged state](../../records/2026-12-22/forwarding.md)
