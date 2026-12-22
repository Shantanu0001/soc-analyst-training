# Evidence register

[Investigation](../README.md) · [File checksums](../SHA256SUMS.txt)

The operator supplied console excerpts and screenshots from a private training environment. This register identifies the exact scope of each artifact. Image files are selected copies of the supplied bytes. Some include a browser loopback address, generic lab bookmarks and product interface labels. No original console dumps, certificate material or VM network identifiers are included here.

| Ref | Artifact | What to inspect |
|---|---|---|
| E01 | [24-hour control](01-short-window.webp) | Statistics shows one row with a zero count. The selected period is recent. |
| E02 | [Warning summaries](02-warning-summary.webp) | Only the December 18 and 22 rows returned. Both show zero. |
| E03 | [Historical count](03-historical-search.webp) | Two populated indexes with explicit search bounds. |
| E04 | [Destination](04-destination.webp) | Last row has the new index, event count zero and size cap. |
| E05 | [Setup choice](05-deployment-server.webp) | Optional deployment server fields were blank at capture. |
| E06 | [Retained events](events.csv) | Operator table transcribed into aggregates. MiB values rounded to three places. The final-hour column is a subset. |
| E07 | [Queue categories](queue.csv) | Counters from the two QUEUE reports. Other errors are in [the timeline](../endpoint.md). |
| E08 | [Deployment log summary](../forwarding.md) | Service status, file sizes, key custody and verification results transcribed from terminal output. |
| E09 | [Historical comparison](../search.md) | The 9 November internal table and earlier blocked search are filed with their respective checkpoints. |

Dates describe the operator session. Exact screenshot acquisition seconds were unavailable. Windows event times were correlated with UTC fields. The search UI's timezone remains unspecified. File hashes attest to the published copies only. The checks cannot establish source authenticity or recreate missing records.
