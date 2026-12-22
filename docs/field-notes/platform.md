# Rebuilding the SIEM baseline

[Infrastructure](../../00-infrastructure/README.md) · [Checkpoints](../engineering-checkpoints/README.md)

## Why the first network test misled me

The analyst guest had a NAT subnet address on its host-only adapter. Its actual NAT adapter had no address. The neighbor lookup failed on the wrong virtual network, so an all-filtered port result could not diagnose the server firewall.

I matched guest interfaces to the two VMware adapters by MAC address. I bound the host-only profile to DHCP without a default route and moved the static lab address, gateway and default route to the NAT adapter. Route selection, a reachable neighbor and four successful replies from Ubuntu confirmed the correction. The Windows guest resolved at the link layer but did not return ICMP replies. Its ICMP policy remained unconfirmed.

The 3 November test from the analyst guest found SSH and the receiver reachable. Web, management and KV Store were filtered from that position. The December policy narrows receiver access further. The [current matrix](../../00-infrastructure/README.md) separates this historical test from current policy.

## Why I backed up before upgrading

The earlier Splunk 10.2.3 installation fell within the affected range for CVE-2026-20253 (SVD-2026-0603) reviewed in November. I limited direct web access and used a local SSH tunnel. A sidecar was present. Disabling that dependency without understanding its consumers could have interrupted other functions.

| Stage | Method | Evidence and residual risk |
|---|---|---|
| Recovery preparation | Created a KV Store backup and a stopped-service archive of Splunk home including apps, indexes and configuration. | Splunk recognized 50 collections. The roughly 8.9 GB archive passed checksum and tar comparison. Runtime sockets were excluded. Both copies shared the VM's disk. |
| Package change | Compared the vendor SHA-512, then installed the 10.2.9 amd64 package using dpkg. | Installer checks passed, file validation reported intact files, index validation included BOTSv3, KV Store reported ready with MongoDB 8.0.32. |
| Correctness | Removed the unsupported local SPL2 preview setting. Restored the missing equals sign in the dataset app's source extraction. | A copy preceding the upgrade already had the malformed extraction. A direct change to app defaults may be lost when the app is replaced. Recheck after updates. |
| Local policy | Enforced blocking of raw scripted lookup writes and required authentication for the recorded Pipeline Builders route. | Effective settings were checked with `btool`. The check returned 0 after corrections. Authentication behavior was not independently exercised. |
| Exposure assessment | Reviewed available access records and service listeners. | No successful exploitation identified in the reviewed records. Gaps in rotated logs prevent a broader conclusion. |

### Effective settings recorded

The three excerpts belong to separate configuration files. Each was checked at its effective scope. They are historical selections for review.

| File | Stanza | Value | Why |
|---|---|---|---|
| limits.conf | lookup | `scripted_lookup_raw_write_enforcement = block` | Restrict raw writes |
| restmap.conf | script:edge-binary-server | `requireAuthentication = true` | Require authentication for this route |
| alert_actions.conf | email | `allowedDomainList = deny_all` | No external email recipients required in the lab |

On 9 November the mail override was owned by the service account with mode 0640. The effective setting was visible after restart, startup checks passed and the banner cleared. No actual email delivery was tested. A separate CLI certificate hostname validation warning persisted in December.

## Operations check

Use the server-side CLI privately. Record exit codes immediately. Report only the intended fields publicly.

```bash
sudo -u splunk /opt/splunk/bin/splunk version
sudo -u splunk /opt/splunk/bin/splunk status
sudo -u splunk /opt/splunk/bin/splunk btool check
sudo -u splunk /opt/splunk/bin/splunk btool alert_actions list email --debug | grep 'allowedDomainList'
sudo ufw status verbose
sudo ss -lntp
```

The next recovery test requires an independent copy and an isolated restore. Validate restored indexes and KV Store against a recorded inventory before claiming recovery readiness.

[Splunk advisory SVD-2026-0603](https://advisory.splunk.com/advisories/SVD-2026-0603.html) · [Splunk email action reference](https://help.splunk.com/en/data-management/splunk-enterprise-admin-manual/10.0/configuration-file-reference/10.0.10-configuration-file-reference/alert_actions.conf)
