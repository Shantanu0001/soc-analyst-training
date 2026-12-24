# What I will practise next

[Home](../README.md) · [Open case](../investigations/next-cloudtrail-identity-review.md)

The last completed lab exercise ends with chapter 17. Everything on this page is proposed. I can continue the investigation training with the historical data while the forwarder stays stopped.

## One case, four sessions

| Session | Work | Deliverable |
|---|---|---|
| 1 · Analyst | Find the two CloudTrail events independently. Separate caller, target, outcome and missing information. | Initial assessment and two plausible explanations. |
| 2 · Investigation | Check linked permissions, later use, source context and evidence of approval. Deduplicate by event ID and preserve tied timestamps. | Short timeline with one evidence reference per statement. |
| 3 · Incident response | Decide whether action is warranted. Ask who depends on the identity, who can approve a change and how to preserve service. | A decision, owner, deadline, recovery check and two-minute handover. |
| 4 · Review | Have a peer or AI challenge a sanitized case summary. Check each objection against the source. Attempt an unfamiliar example without assistance. | Corrections, time spent and any changed decision. |

## Add one responsibility at a time

- **Detection engineering.** Before writing a rule, predict outcomes for approved provisioning, unauthorized linked actions, denied calls, different targets, duplicates and missing target fields. Save the failed cases as regression tests.
- **Automation.** Start with a read-only validator for missing fields, duplicate IDs and log resets. Compare the result with a small manual example. Keep action and approval outside the validator. The current evidence verifier checks documents and arithmetic only.
- **AI review.** Use invented or redacted data, keep untrusted log text separate from instructions and verify every factual statement. Measure missed evidence, invented claims and total review time against your own unaided work. Never send private exhibits or credentials.
- **Endpoint analysis.** Inspect the original indexed XML to explain the 72 registry events. The aggregate CSV cannot identify a writer. Follow the relevant process GUIDs before proposing any filter.
- **Service recovery.** Practise an interruption that leaves customer requests outstanding. Keep the original system, preserve evidence, identify approvals, test a separate recovery copy and reconcile outside records before releasing work. A successful boot alone cannot establish that a business transaction was safe.

## How I will judge progress

Can another person reproduce the decision from my references, point to the unanswered question and tell who acts next? Can I do it again on a new case without a supplied search? A lab can exercise that judgment. It cannot demonstrate real on-call responsibility, customer impact or team experience.

[Reusable case worksheet](case-worksheet.md) · [NIST NICE work roles](https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center/resources/occupations-jobs-and-work)
