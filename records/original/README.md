# The first 47 exhibits

[Chapters](../../README.md) · [Corrections](corrections.md) · [Searches](searches/README.md) · [Integrity manifest](SHA256SUMS.txt) · [Packet review](packet-review.md) · [Full inventory table](exhibits.csv)

The numbers below identify saved images across both original projects. The old filenames restarted at 01 in each exercise. They are evidence numbers within this register. The separate December 22 register uses its own numbering.

The linked excerpts are crops of the actual screenshots. They isolate relevant columns or the original filter. They omit machine names, private identifiers and the full command output. The other entries describe the original screens in words. The private archive keeps full-size originals. The count of images is different from the count of unique searches or incidents.


## Windows and TheHive

| Ref | View | What to look for |
|---|---|---|
| [E01](../../investigations/01-first-windows-lab.md) | [Windows log inventory](exhibits/1-sources.png) | Five source types total 11,994. This view shows where the data arrived. |
| [E02](../../investigations/01-first-windows-lab.md) | [Sysmon event mix](exhibits/2-event-mix.png) | 8,558 events grouped into twelve kinds. ID 10 is absent from this sample. |
| [E03](../../investigations/02-password-guessing.md) | [Shell activity](exhibits/3-original-filter.png) | Three hits. Two share a timestamp. The original filter includes the exercise runner. |
| [E04](../../investigations/03-lsass-search.md) | [LSASS search, first view](exhibits/4-broad-search.png) | The search sets severity. It matches two text fragments. |
| [E05](../../investigations/03-lsass-search.md) | LSASS search, continuation | Additional rows of the same result. Applications mentioned in a command may never have completed. |
| [E06](../../investigations/03-lsass-search.md) | LSASS search, final view | Check the rows where LSASS itself starts before counting suspicious actions. |
| [E07](../../investigations/04-encoded-powershell.md) | [PowerShell matches](exhibits/7-encoding.png) | Four rows. Compare the shorter flags with the later manual example. |
| [E08](../../investigations/03-lsass-search.md) | Raw Sysmon record | The record reports a process start. The parent field is the clue to investigate. |
| [E09](../../investigations/02-password-guessing.md) | Password exercise definition | The console describes a test. This screen does not report an authentication result. |
| [E10](../../investigations/03-lsass-search.md) | LSASS exercise definition | The console displays details for one test. Execution status remains separate. |
| [E11](../../investigations/04-encoded-powershell.md) | PowerShell console | The manual demonstration provides context for the message in the search. |
| [E12](../../investigations/05-thehive-handover.md) | [TheHive queue](exhibits/12-case-queue.png) | Test case 1 and exercises 2–4. All four show New. |
| [E13](../../investigations/05-thehive-handover.md) | Case 3 detail | General tab, severity and description. No completed task view. |

## BOTSv3

| Ref | View | What to look for |
|---|---|---|
| [E14](../../investigations/06-botsv3-inventory.md) | Host ranking | Top 20 hosts. The job reports 2,083,056 events. |
| [E15](../../investigations/06-botsv3-inventory.md) | [Sourcetype ranking](exhibits/15-inventory.png) | 107 groups from 1,944,092 events. Different job and earlier boundary. |
| [E16](../../investigations/07-web-dns-and-transfers.md) | HTTP clients | Top requester has 2,207 entries. Direction depends on which side of the request is local. |
| [E17](../../investigations/07-web-dns-and-transfers.md) | [HTTP misses](exhibits/17-misses.png) | 447 records grouped into 114 destination and path rows. |
| [E18](../../investigations/07-web-dns-and-transfers.md) | DNS activity | Internal services, cloud services and mail names lead the query ranking. |
| [E19](../../investigations/07-web-dns-and-transfers.md) | Long names | The top results include 72-character reverse DNS names. |
| [E20](../../investigations/07-web-dns-and-transfers.md) | TCP volume | The first pair exceeds 108 MiB. Direction needs checking. |
| [E21](../../investigations/07-web-dns-and-transfers.md) | HTTP volume | The same pair appears in the HTTP results. Check for overlapping measurements. |
| [E22](../../investigations/08-cloud-and-logons.md) | [AWS request types](exhibits/22-api-counts.png) | 6,571 API records. Counts alone cannot establish the outcome. |
| [E23](../../investigations/08-cloud-and-logons.md) | [Identity changes](exhibits/23-calls.png) | Two API calls in a single displayed second. The target identity is absent from this table. |
| [E24](../../investigations/08-cloud-and-logons.md) | Windows failures | Three source events, four account groups and six grouped memberships. |
| [E25](../../investigations/07-web-dns-and-transfers.md) | Path table, continuation | Additional PHP names from the missing-path search in E17. |
| [E26](../../investigations/08-cloud-and-logons.md) | API list, continuation | CloudTrail operation counts from the other end of the table. |
| [E27](../../investigations/08-cloud-and-logons.md) | Windows successes | 427 events, limited to ten groups for display. Services dominate. |
| [E28](../../investigations/06-botsv3-inventory.md) | VPC flow fields | 97,448 records and 11 fields in a summary. Traffic fields were missing from the view. |
| [E29](../../investigations/08-cloud-and-logons.md) | [Category totals](exhibits/29-groups.png) | 878 events in four returned categories. No unified attack sequence. |

## January packet exercise

| Ref | View | What to look for |
|---|---|---|
| [E30](../../investigations/09-january-packet-analysis.md) | [January exercise inventory](exhibits/30-jan-logs.png) | The extracted Zeek logs include DHCP, HTTP, LDAP and TLS sources for further review. |
| [E31](../../investigations/09-january-packet-analysis.md) | January connections | A single internal originator appears against the supplied responder. Sort by timestamp. |
| [E32](../../investigations/09-january-packet-analysis.md) | January DNS | The answer connects the exercise name to the supplied address in that interval. |
| [E33](../../investigations/09-january-packet-analysis.md) | January Kerberos | The displayed requests supply a principal and host-related service names. |
| [E34](../../investigations/09-january-packet-analysis.md) | January Ethernet sources | Nine consistent addresses. One row shows a gateway and two IP headers. |
| [E35](../../investigations/09-january-packet-analysis.md) | SAMR field catalogue | The parser exposes multiple possible full-name fields. |
| [E36](../../investigations/09-january-packet-analysis.md) | January directory response | A name appears five times. Match the request before attributing it. |

## February packet exercise

| Ref | View | What to look for |
|---|---|---|
| [E37](../../investigations/10-february-packet-analysis.md) | [February exercise inventory](exhibits/37-feb-logs.png) | Check that both HTTP and TLS logs exist before using absence as evidence. |
| [E38](../../investigations/10-february-packet-analysis.md) | Port and service | The selected connection shows HTTP on TCP 443. |
| [E39](../../investigations/10-february-packet-analysis.md) | TLS search | The destination search prints no matching lines. |
| [E40](../../investigations/10-february-packet-analysis.md) | TLS positive control | The same client has TLS entries for other destinations. |
| [E41](../../investigations/10-february-packet-analysis.md) | February DNS | An answer links the selected name and responder. |
| [E42](../../investigations/10-february-packet-analysis.md) | February Kerberos | A user and workstation appear before the connection. Missing fields require context. |
| [E43](../../investigations/10-february-packet-analysis.md) | February Ethernet sources | Ten displayed packets agree. The rest have not been counted here. |
| [E44](../../investigations/10-february-packet-analysis.md) | Account operations | The visible sequence includes a domain listing and a user query during logon. |
| [E45](../../investigations/10-february-packet-analysis.md) | February directory response | Frame 339 yields a full-name field. Request binding still needs review. |
| [E46](../../investigations/10-february-packet-analysis.md) | [Reassembled stream](exhibits/46-response.png) | Request and reply framing supports readable HTTP on the selected connection. |
| [E47](../../investigations/10-february-packet-analysis.md) | Stream continuation | More messages from the same conversation. Opaque content remains. |
