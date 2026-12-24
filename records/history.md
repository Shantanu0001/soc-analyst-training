# Where the work came from

[Home](../README.md) · [Preservation decision](../investigations/11-preserving-the-original-work.md) · [Record index](README.md)

## Three kinds of dates

I use the time of the activity for an event timeline, the time of my work for a lab journal and the Git date to trace a revision. These dates can be years apart. A 2018 CloudTrail record and data in `main` from 2024 tell us about indexed history. Neither dates the start of this course.

| Date or source | What I can place |
|---|---|
| 15–16 May 2026 | First dated test case, three exercise cases, Windows and TheHive images. The initial upload was `eb6bcbe`. Three case README updates followed, LSASS `06b6642`, authentication `b307207` and PowerShell `b2b8eaa`. |
| May file listings and 27 May search bounds | The packet directories display May 22 and 25 file times. BOTSv3 screenshots show May 27 search cutoffs. Their precise study order is unresolved. |
| 20–28 October | Four quota warnings. The SPL headers carry an October 31 review date. I have no complete day-by-day work log for the gap after May. |
| 1 November | `30b2fa2` preserved the archive, `0a5e728` established the new structure and `0c8e4a0` recorded the working rules. The original Git label was `pre-rebuild-2026-11-01`. |
| 3–9 November | The 3 November engineering record was committed on 5 November as `dc5f9ab`. The Sysmon follow-up was `540f9f8`. The mail restriction was `0b54497`. |
| 22 December | Private work through CA staging was recorded as `3eaa5f6`. The first release candidate `b010770` assumed the older May parent. |
| 23 December | The remote README had advanced to `ec5f730`. I stopped, reviewed the change and based `f6cfa3d` on the new parent. Four failed previews led to static SVGs in `537b3e4`. |
| 23 December · merge | [PR 1](https://github.com/Shantanu0001/soc-analyst-training/pull/1) merged those two changes. The recorded [44-file public baseline](https://github.com/Shantanu0001/soc-analyst-training/tree/103182f0aac09407eba9acf11f371f26075db59c) covered activity through 22 December. I checked the merge parents, contents and local fast-forward. |
| 23 December · local record | The local tag `soc-lab-baseline-2026-12-23` and local main pointed to `103182f`. I recorded the merge privately as `0a2b089`, eight files changed. The service test failed later in the lab record. |
| 24 December | A controlled retry succeeded. Subsequent clock checks remained inconclusive. These observations come from the session transcript and displayed results. This reading edition is a separate export. |

## What the first README edits changed

Two May edits removed references to technique-page screenshots that were missing from the initial tree. The authentication edit changed note formatting. These edits did not add new lab results. The two referenced images were absent from both recovered sources. The remaining exercise screenshots are indexed individually.

## How to trace a result

Follow a numbered chapter to its exhibit or dated record. The early exhibits preserve the sequence of the original project folders. The dated engineering records show what was known **on that day**. A pending item in the December 22 file can have an outcome on December 24.

The private inventory checks the original archive against 65 recorded digests and compares 21 paths from the saved May Git tree. It also records the 118 tracked files in the supplied rebuild snapshot and the later 144-path engineering working tree. These are overlapping snapshots. I count reused images once. I retained revision references rather than embedding Git internals.

I kept private records, raw identifiers and old operating scripts outside this reader copy. Some screenshots were visible only in chat. I transcribed their results and have not manufactured replacements. The original PCAP files, VM disks, raw 102-event export and a complete shift log were unavailable.
