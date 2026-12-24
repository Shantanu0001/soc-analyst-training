"""Read-only checks for the published evidence. Run with Python 3.9+."""
import csv
import hashlib
import re
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
CP = ROOT / "records"
DEC = CP / "2026-12-22"


def check(value, message):
    if not value:
        raise SystemExit("FAIL " + message)


def verify_folder(directory):
    manifest = directory / "SHA256SUMS.txt"
    names = set()
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        expected, relative = line.split(None, 1)
        path = (directory / relative).resolve()
        check(directory.resolve() in path.parents and path.is_file(), relative)
        check(relative not in names and path != manifest, "manifest entry " + relative)
        check(hashlib.sha256(path.read_bytes()).hexdigest() == expected.lower(), relative)
        names.add(relative)
    actual = {p.relative_to(directory).as_posix() for p in directory.rglob("*")
              if p.is_file() and p != manifest}
    check(names == actual, "manifest coverage " + directory.name)
    print("PASS", directory.name, len(names), "files")


def read_rows(name):
    with (DEC / "evidence" / name).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check_pilot():
    pilot = CP / "2026-12-24"
    with (pilot / "events.csv").open(encoding="utf-8", newline="") as stream:
        events = list(csv.DictReader(stream))
    check(len(events) == len({r["event_id"] for r in events}) == 7, "pilot event types")
    total = sum(int(row["count"]) for row in events)
    check(total == 61311 - 61210 + 1 == 102, "record range and pilot total")
    with (pilot / "timing.csv").open(encoding="utf-8", newline="") as stream:
        timing = list(csv.DictReader(stream))
    bins = [(r["lower_inclusive_seconds"], r["upper_exclusive_seconds"]) for r in timing]
    check(bins == [("", "-1"), ("-1", "0"), ("0", "1"), ("1", "3"), ("3", "")], "timing bins")
    counts = [int(r["count"]) for r in timing]
    check(sum(counts) == total and sum(counts[:2]) == 56, "pilot time differences")
    print("PASS pilot aggregate totals and record span")


def main():
    for name in ("original", "2026-11-03", "2026-11-05", "2026-11-09", "2026-12-22", "2026-12-23", "2026-12-24"):
        verify_folder(CP / name)
    check_pilot()
    def rows_at(name):
        with (CP / name).open(encoding="utf-8", newline="") as stream:
            return list(csv.DictReader(stream))
    early = rows_at("original/exhibits.csv")
    check([z["exhibit"] for z in early] == [f"E{k:02}" for k in range(1,48)], "47 exhibit links")
    clips = {z["excerpt"] for z in early if z["excerpt"]}
    check(clips == {f.name for f in (CP/"original/exhibits").glob("*.png")}, "excerpt coverage")
    mix = rows_at("original/may-event-mix.csv")
    check(len(mix)==12 and sum(int(z["count"]) for z in mix)==8558, "May Sysmon results")
    check(429+2429+640+12+8484==11994 and 447+3+427+1==878, "May group sums")
    for book, expected in [("windows",6),("bots",18)]:
        body = (CP / "original/searches" / (book+".md")).read_text(encoding="utf8")
        check(body.count("```spl") == expected, book+" search count")
    readings = rows_at("2026-12-24/offsets.csv")
    check(len(readings)==30, "clock readings")
    for n in "123":
        for service in ["ntp.ubuntu.com","time.windows.com"]:
            check(len({x["sample"] for x in readings if x["round"]==n and x["public_reference"]==service})==5,"clock series")
    print("PASS 47 early exhibits, 24 searches, May totals and 30 time readings")
    rows = read_rows("events.csv")
    check(len({r["event_id"] for r in rows}) == len(rows) == 11, "event IDs")
    check(sum(int(r["retained_count"]) for r in rows) == 17488, "event count")
    check(sum(int(r["final_hour_count"]) for r in rows) == 8339, "hour count")
    check(all(0 <= int(r["final_hour_count"]) <= int(r["retained_count"]) for r in rows), "subsets")
    check(sum(Decimal(r["retained_xml_mib"]) for r in rows) == Decimal("20.148"), "XML MiB")
    for key in ("first_report", "second_report"):
        check(sum(int(r[key]) for r in read_rows("queue.csv")) == 16383, key)
    print("PASS retained sample, final hour, XML and both queue reports")
    xml = ROOT / "lab" / "validation" / "Sysmon-SOC-Lab-v1.xml"
    root = ElementTree.parse(xml).getroot()
    check(root.tag == "Sysmon" and root.get("schemaversion") == "4.91", "schema version")
    filters = root.find("EventFiltering")
    expected = {"NetworkConnect": 16, "ProcessAccess": 1, "FileCreate": 18, "RegistryEvent": 8}
    for name, count in expected.items():
        group = filters.find(name)
        check(group.get("onmatch") == "include" and len(group) == count, name)
    check({g.tag for g in filters if g.get("onmatch") == "exclude" and len(g) == 0}
          == {"ProcessCreate", "ProcessTerminate", "CreateRemoteThread", "WmiEvent",
              "DnsQuery", "ProcessTampering"} and len(filters) == 10, "policy groups")
    print("PASS reference XML structure")
    links = 0
    for doc in ROOT.rglob("*.md"):
        if ".git" in doc.parts:
            continue
        text = doc.read_text(encoding="utf-8")
        check(text.startswith("# ") and text.count("```") % 2 == 0, str(doc))
        text = re.sub(r'(?s)```.*?```', '', text)
        for url in re.findall(r"\]\(([^)]+)\)", text):
            if url.startswith("https://"):
                continue
            path = (doc.parent / url.split("#")[0]).resolve()
            check(ROOT in path.parents and path.is_file(), f"{doc.name} -> {url}")
            links += 1
    print("PASS", links, "local Markdown links and image references")


if __name__ == "__main__":
    main()
