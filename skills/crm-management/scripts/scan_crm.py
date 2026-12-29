"""Find duplicates and gaps in CRM exports. Reads CSV files and never touches the CRM.

  python3 scan_crm.py --companies companies.csv --contacts contacts.csv --deals deals.csv --out findings.csv

Column names default to HubSpot exports. Any that are missing are skipped and reported.
Every match is a candidate for a person to check, not a decision.
"""
import argparse
import csv
import re
from collections import defaultdict

COLUMNS = {
    "company": {
        "id": ["Record ID", "Record ID - Company", "Company ID", "id"],
        "name": ["Company name", "Name", "name"],
        "domain": ["Company Domain Name", "Company domain name", "Domain", "domain"],
        "owner": ["Company owner", "Owner", "owner"],
        "contacts": ["Number of Associated Contacts", "Associated Contact IDs", "Associated Contact", "contacts"],
    },
    "contact": {
        "id": ["Record ID", "Record ID - Contact", "Contact ID", "id"],
        "first": ["First Name", "First name", "first"],
        "last": ["Last Name", "Last name", "last"],
        "email": ["Email", "email"],
    },
    "deal": {
        "id": ["Record ID", "Record ID - Deal", "Deal ID", "id"],
        "name": ["Deal Name", "Deal name", "name"],
        "company": ["Associated Company IDs", "Associated Company", "company"],
        "contact": ["Associated Contact IDs", "Associated Contact", "contact"],
        "close": ["Close Date", "Close date", "close"],
    },
}
TEST_DOMAINS = {"yopmail.com", "mailinator.com", "test.com", "example.com", "guerrillamail.com", "10minutemail.com", "tempmail.com"}
SHARED_DOMAINS = {"bit.ly", "bitly.com", "linktr.ee", "facebook.com", "instagram.com", "linkedin.com", "google.com", "gmail.com"}
SUFFIXES = {"inc", "llc", "ltd", "limited", "corp", "corporation", "co", "company", "gmbh", "plc", "sa", "bv"}


def load(path, kind):
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        found = {}
        for field, options in COLUMNS[kind].items():
            found[field] = next((c for c in options if c in (reader.fieldnames or [])), None)
        missing = [k for k, v in found.items() if v is None]
        if missing:
            print(f"{kind}: no column found for {', '.join(missing)}. Checks that need them are skipped")
        rows = [{k: (r.get(c) or "").strip() if c else None for k, c in found.items()} for r in reader]
    return rows


def clean_domain(value):
    value = re.sub(r"^https?://", "", (value or "").lower().strip())
    return re.sub(r"^www\.", "", value).split("/")[0]


def clean_name(value):
    words = re.sub(r"[^\w\s]", " ", (value or "").lower()).split()
    while len(words) > 1 and words[-1] in SUFFIXES:
        words.pop()
    return " ".join(words)


def is_test_domain(domain):
    return any(domain == t or domain.endswith("." + t) for t in TEST_DOMAINS)


def groups(rows, key):
    out = defaultdict(list)
    for r in rows:
        k = key(r)
        if k:
            out[k].append(r)
    return {k: v for k, v in out.items() if len(v) > 1}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--companies")
    p.add_argument("--contacts")
    p.add_argument("--deals")
    p.add_argument("--out", default="findings.csv")
    a = p.parse_args()
    if not (a.companies or a.contacts or a.deals):
        p.error("give at least one export")
    found = []

    def add(problem, record, r, detail=""):
        found.append((problem, record, r["id"] or "", detail))

    if a.companies:
        rows = load(a.companies, "company")
        for r in rows:
            r["site"], r["key"] = clean_domain(r["domain"]), clean_name(r["name"])
            if r["site"] in SHARED_DOMAINS:
                add("Website is a shared site, not theirs", "company", r, r["site"])
            if is_test_domain(r["site"]) or re.fullmatch(r"test( .*)?|.* test", r["key"]):
                add("Possible test record", "company", r, r["name"] or r["site"])
            if r["name"] == "":
                add("No name", "company", r, r["site"])
            if r["owner"] == "":
                add("No owner", "company", r, r["name"] or r["site"])
            if r["contacts"] in ("", "0"):
                add("No contact", "company", r, r["name"] or r["site"])
        same_site = groups(rows, lambda r: "" if r["site"] in SHARED_DOMAINS else r["site"])
        for site, g in same_site.items():
            for r in g:
                add("Same website", "company", r, f"{site} | {r['name'] or 'no name'}")
        for name, g in groups(rows, lambda r: r["key"]).items():
            sites = {r["site"] for r in g}
            if len(sites) > 1 or sites <= SHARED_DOMAINS | {""}:
                for r in g:
                    add("Same name, different or missing website", "company", r, f"{name} | {r['site'] or 'no website'}")

    if a.contacts:
        rows = load(a.contacts, "contact")
        for r in rows:
            if is_test_domain((r["email"] or "").lower().split("@")[-1]):
                add("Possible test record", "contact", r, r["email"])
        for email, g in groups(rows, lambda r: (r["email"] or "").lower()).items():
            for r in g:
                add("Same email", "contact", r, email)
        full = groups(rows, lambda r: f"{r['first']} {r['last']}".lower() if r["first"] and r["last"] else "")
        for name, g in full.items():
            emails = {(r["email"] or "").lower() for r in g}
            if len(emails) > 1 or emails == {""}:
                for r in g:
                    add("Same name, different or missing email", "contact", r, f"{name} | {r['email'] or 'no email'}")

    if a.deals:
        rows = load(a.deals, "deal")
        for r in rows:
            for field, label in (("company", "No company"), ("contact", "No contact"), ("close", "No close date")):
                if r[field] == "":
                    add(label, "deal", r, r["name"] or "")
        for name, g in groups(rows, lambda r: clean_name(r["name"])).items():
            for r in g:
                add("Same deal name", "deal", r, name)

    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Problem", "Record type", "Record ID", "Detail"])
        w.writerows(found)
    counts = defaultdict(int)
    for problem, record, _, _ in found:
        counts[(record, problem)] += 1
    for (record, problem), n in sorted(counts.items()):
        print(f"{n:6}  {record}: {problem}")
    print(f"\n{len(found)} findings saved to {a.out}. Check each one before changing anything")


if __name__ == "__main__":
    main()
