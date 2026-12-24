# 08 · Two AWS changes in the same second

[Contents](../README.md) · [Previous](07-web-dns-and-transfers.md) · [Original evidence](../records/original/README.md)

**BOTSv3 · Steps 7–11 · CloudTrail and Windows authentication**

One small result deserved more investigation than the largest traffic pair. I found two requests to the AWS identity service in the same second. If someone created a user and gave that user a key without approval, access might survive the session. Routine provisioning could produce the same two names.

## Steps 7 and 8 · Who made the request, and who received access?

The CloudTrail search returned **6,571 events**. Among them were 1,798 configuration evaluation status requests, 582 `RunInstances` records, 346 `DescribeInstances`, 332 `AssumeRole`, 304 `GetCallerIdentity` and 292 `Decrypt`. An API event count does not tell me how many instances were created or whether a particular action succeeded.

![E22 · CloudTrail request counts](../records/original/exhibits/22-api-counts.png)

I filtered for user creation, access-key creation, policy attachments, inline policies and group additions. The result showed two events with the same displayed actor and source address at **20 August 2018, 09:16:12**. The screen did not identify its time zone.

![E23 · The two API names in the displayed order](../records/original/exhibits/23-calls.png)

The key request appeared first on screen. I cannot infer order from that tie. I also left out the target user, error and response fields. The two rows are the start of a case. If successful and linked, the next question is whether the user received any effective permissions and whether anyone used the key. [AWS record fields](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html) · [What I would investigate next](next-cloudtrail-identity-review.md).

## Steps 9 and 10 · Why three failures became six

The Windows failure search returned **three** 4625 events. Grouping the account field produced **four rows** with counts 2, 2, 1 and 1. A multivalue field can include the subject and the target of a single event. The counts add up to six memberships. The source address was a dash throughout.

The corresponding 4624 search returned 427 events. The top ten rows were dominated by services, including 409 for SYSTEM. A user of interest in the failure table did not appear in the displayed top ten. I had no source match or ordered pair that established a successful follow-up. My early conclusion about a compromised account went beyond the evidence.

## Step 11 · Why I retired the attack timeline

I wrote a `case` expression and gave each branch an attack-stage name. The result below shows the original labels. I now read the table by its actual predicates.

![E29 · Four rows in the original classifier. The expected second label is missing.](../records/original/exhibits/29-groups.png)

| Original label | Actual predicate | Count |
|---|---|---:|
| Reconnaissance | HTTP 404 | 447 |
| Exploitation attempt | HTTP POST after the preceding test | No row |
| Brute force | Windows 4625 | 3 |
| Successful login | Windows 4624 | 427 |
| Persistence | CloudTrail CreateUser | 1 |

The four counts add to 878. A first-match expression can assign a POST that returned 404 to the first branch. A missing branch also warrants a field and case check. A table sorted by the labels I wrote cannot show that one actor moved through five stages. I would retire these labels from any alert queue and keep the original as a lesson in how a query can bias an investigation.

[Search notebook](../records/original/searches/bots.md) · [Review of the original claims](../records/original/corrections.md)

[Next · January packet investigation](09-january-packet-analysis.md)
