# 9 November 2026 · Separate hardening from recovery

The [recipient restriction](../../investigations/12-network-repair-and-splunk-upgrade.md) appeared in the effective configuration after restart. The warning banner disappeared. No outbound message was tested. The saved checkpoint left license recovery open.

A later check the same day still showed `warnct=4` and `winsz=30`. One warning belonged to the former trial pool and three to Free. A date estimated from one warning proved insufficient to declare recovery.

![Internal history from October to 9 November with the last count at four](warning-history.png)

A Windows query that suppressed errors initially returned zero. An explicit channel lookup showed access denied. An elevated check then returned 17,695 retained records, an enabled circular channel and recent IDs 22, 5 and 11. A process-create record appeared at 10:54:04 following a benign process test. The truncated message did not establish the exact process identity.

The earlier firewall note conflicted with the subsequent rule list. [December evidence](../../lab/README.md) shows the newer policy. [Checkpoint history](../README.md)
