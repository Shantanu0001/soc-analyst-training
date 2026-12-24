# 07 · Sorting web probes from missing icons

[Contents](../README.md) · [Previous](06-botsv3-inventory.md) · [Original evidence](../records/original/README.md)

**BOTSv3 · Steps 3–6 · HTTP, DNS and TCP**

I initially thought a high count beside a public address meant an internal host had called out to it. The column I had grouped on was `src_ip` in an HTTP request table. That made the address a requester. To decide direction I still needed the destination and the network boundary.

## Steps 3 and 4 · Which paths failed?

E16 showed 24,191 HTTP events. The busiest requester had 2,207. One public requester had 839. I then filtered for 404 responses and grouped the result by destination and path. I had dropped the requester from the grouping. That meant I could no longer attribute the pattern to any of the top clients.

![E17 · Path and count columns from the 404 search. A missing site icon leads the table.](../records/original/exhibits/17-misses.png)

**447 events, 114 destination and path combinations.** The same site icon accounted for counts of 52, 18 and 5 on different rows. A cluster of PHP names attracted four to eight requests each on one server. E25 continues the same result. The cluster is a reasonable lead for automated probing. A 404 tells me the response the client received. It does not settle whether an application was compromised.

For a second pass I would keep both sides of the conversation. This is a proposed search. Check field extraction first.

```spl
index=botsv3 sourcetype=stream:http earliest=1 latest=now
| stats count AS requests count(eval(status=404)) AS misses
    count(eval(status=200)) AS successes BY src_ip dest_ip uri_path
| where misses>0
| sort 0 - misses
```

If a path has both outcomes, I would put the original requests in order, check method, response body or size and server activity, and consider a custom error page. I never demonstrated that a specific requester progressed from a failed request to execution.

## Step 5 · Did long DNS names help?

I grouped 218,456 DNS records by query. An internal service name appeared 5,684 times, a managed database endpoint 814, a mail endpoint 721 and a systems management endpoint 422. Their presence makes sense in a business network. Ownership and the originating process still matter.

A length filter above 40 characters returned a top list dominated by 72-character IPv6 reverse lookups ending in `ip6.arpa`. These names encode the address in reverse DNS. Length alone selected ordinary traffic. A useful next test would separate reverse lookups and compare repeated unique labels per client and parent domain against a baseline. E19 is a limited view. I cannot exclude tunnelling elsewhere.

## Step 6 · Was the largest transfer an upload?

| View | Records searched | Leading pair |
|---|---:|---|
| E20 · TCP | 84,031 | 108.24 MiB |
| E21 · HTTP | 24,191 | 109,168,596 bytes, displayed as 104.11 MiB |

The SPL divided by 1,024 twice. The original label said MB. I use MiB here. These two views can describe overlapping traffic, so I did not add them. A second TCP pair showed 86.24 MiB. An internal pair reached 56.35 MiB.

I would check how the sensor defines `bytes_out`, the direction of the request and response, destination ownership, URI and user agent. A software update is plausible. Without those checks the volume cannot establish data theft.

**Decision.** Retain the clustered paths as an open lead. Deprioritize the long-name sample. Keep the volume result as context. None of the three proves a breach. [Original searches and untested pivots](../records/original/searches/bots.md).

[Next · AWS and Windows logons](08-cloud-and-logons.md)
