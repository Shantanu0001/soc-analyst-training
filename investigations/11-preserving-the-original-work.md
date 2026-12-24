# 11 · What I saved before replacing the lab

[Contents](../README.md) · [Previous](10-february-packet-analysis.md)

**October to 1 November 2026 · Change record**

Two problems came together. I had a local project that readers of the original repository could not see. I also had a receiver that had already gone over its indexing allowance. A new dashboard would solve neither problem.

## Four warnings and an unexpected cost

The October record shows overages on the 20th, 25th, 27th and 28th. The first message referred to a trial, the rest to Free. The last rollover showed 534,176,343 bytes against 524,288,000, an excess of 9,888,343 bytes. Windows 10 Sysmon was a major contributor. The consequence I could demonstrate was losing ordinary search capability while trying to investigate the lab. I have no basis for a monetary loss estimate.

I set a zero-cost constraint. I would keep the old indexes, measure what the new machine generated locally and run a short test before considering regular collection. A storage ceiling limits how much is retained. It does not limit how many new bytes count toward a daily allowance.

## Why there were two versions of the old work

On 16 May I uploaded the Windows project and revised the README three times. The resulting Git snapshot contained 21 files. My separate project copy had the Windows work **and** the dataset and packet investigations. The three SPL headers record a review on 31 October. By 1 November, the public clone and that copy had diverged.

| Comparison by path | Count | What I did |
|---|---:|---|
| Same bytes in both | 10 | Verified the content once in each source. |
| Same path, different bytes | 8 | Preserved the revision distinction. Earlier descriptions and query filters could disagree. |
| Only in the project copy | 47 | Kept the work that the original Git tree could not recover. |
| Only in the Git tree | 3 | Verified that the three renamed LSASS screenshots were identical to their counterparts. |

The project copy has 65 items. The Git side has 21. Their union has 68 distinct paths. **The 47 project-only paths and the 47 screenshots are different sets with the same count.** A clone of the May project alone would lose the second project.

I kept a separate copy under a dated archive and checked all 65 file hashes. I kept the pre-rebuild Git reference and worked locally. [The exhibit register](../records/original/README.md) maps the pictures. [The corrections](../records/original/corrections.md) explain why I changed conclusions even where the screenshots stayed the same.

## A short record of failed checks

- The initial extracted working copy had no Git metadata. I used a separate clone to establish history. A later rebuild ZIP did contain Git internals. Packaging a whole directory could expose private details.
- A PowerShell loop did not pipe as written. I captured the result first. Encoding faults and line-ending warnings made reports look like source edits. I checked original bytes and exit codes.
- One guard compared an abbreviated commit with a full ID. A copied screenshot digest also contained a transcription error. I matched formats and calculated digests directly.
- Commands pasted separately kept running after an earlier error. I moved the checks into single units and verified the resulting state. During checkpoint import I also had to create the missing extraction folder and check line endings after checkout.

## What changed on the machines

| First project | Rebuild | Reason |
|---|---|---|
| Windows 10 evaluation target | Windows 11 Pro guest | Review actual fields and collection rules on the replacement machine. |
| Older Sysmon policy, no access rows in the displayed sample | Locally tested policy with an LSASS access filter | Answer the question I could not answer in May. |
| Mixed Windows data in `main` | Short, one-channel pilot in `win_sysmon` | Recognize new arrivals and measure the cost separately. |
| Kali with TheHive | Kali Purple for administration and search | Verify network paths before relying on them. I have no evidence of a TheHive migration. |
| Splunk 10.2.3 on Ubuntu | Backup, upgrade to 10.2.9, later TLS receiver | Keep the old data while repairing the platform. |

I gave priority to junior analyst investigations, then detection engineering. The plan called for a host inventory before adding more VMs. I measured parts of the Ubuntu guest, but I still owe a full host and snapshot budget. I also left repository-wide licensing open because an old template did not settle rights to third-party material.

[Publication history and source boundaries](../records/history.md) · [Guest inventory](../lab/README.md)

[Next · Network and Splunk repairs](12-network-repair-and-splunk-upgrade.md)
