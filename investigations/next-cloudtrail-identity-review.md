# Open investigation · Two AWS identity changes in the same second

[Home](../README.md) · [Original finding](08-cloud-and-logons.md) · [Previous investigation](17-clock-investigation.md)

In the historical BOTSv3 training data, I found a `CreateUser` request and a `CreateAccessKey` request with the same timestamp. I have yet to establish whether either operation succeeded or whether the requests concerned the same user. A timestamp tie cannot establish the order of the calls.

## What would change my assessment?

| Question | Evidence to check |
|---|---|
| Did both requests succeed? | Review each event ID, error details and response fields in the original CloudTrail records. Preserve missing fields as unknown. |
| Who acted, and who received access? | Compare the calling identity, target user and account for each request. Check whether the targets match. |
| Was the activity expected? | Look for an approved change or routine provisioning activity. If the records are unavailable, identify the owner who could confirm the request. |
| What exposure followed? | Look for permission changes and subsequent activity attributable to the identity. Document the search window and gaps. |

The next deliverable is an escalation decision with a timeline, the strongest alternative explanation and the evidence still needed. I will keep raw identifiers private.

## How I will test a detection

Before writing a rule, I will define the expected outcome for six examples. They cover linked successful requests, approved provisioning, denied requests, unrelated targets, duplicate records and a missing target. The rule and test results are still pending.

[CloudTrail record fields](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html) · [Open engineering checks](../lab/README.md)
