import argparse
import csv
import json
import os
import urllib.request

API_URL = "https://remoteok.com/api"


def clean(text):
    # some titles come double encoded, fix them if possible
    try:
        return str(text).encode("latin1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return str(text)


def fetch_jobs():
    req = urllib.request.Request(API_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description="Collect remote jobs into a csv file")
    parser.add_argument("--keyword", default="", help="only keep jobs matching this word")
    parser.add_argument("--out", default="jobs.csv")
    parser.add_argument("--only-new", action="store_true", help="skip jobs already saved in seen.json")
    args = parser.parse_args()

    old_ids = set()
    if args.only_new and os.path.exists("seen.json"):
        with open("seen.json", encoding="utf-8") as f:
            old_ids = set(json.load(f))

    jobs = fetch_jobs()
    rows = []
    seen = set()
    for job in jobs:
        # first item is a legal notice, not a job
        if not job.get("id") or not job.get("position"):
            continue
        if job["id"] in seen or str(job["id"]) in old_ids:
            continue
        seen.add(job["id"])
        text = " ".join([
            str(job.get("position", "")),
            str(job.get("company", "")),
            " ".join(job.get("tags") or []),
            str(job.get("description", "")),
        ]).lower()
        if args.keyword and args.keyword.lower() not in text:
            continue
        rows.append({
            "id": job.get("id", ""),
            "position": clean(job.get("position", "")),
            "company": clean(job.get("company", "")),
            "location": clean(job.get("location", "")),
            "tags": "; ".join(job.get("tags") or []),
            "date": job.get("date", ""),
            "url": job.get("url", ""),
        })

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "position", "company", "location", "tags", "date", "url"])
        writer.writeheader()
        writer.writerows(rows)

    if args.only_new:
        all_ids = sorted(old_ids | {str(r["id"]) for r in rows})
        with open("seen.json", "w", encoding="utf-8") as f:
            json.dump(all_ids, f)

    print(f"saved {len(rows)} jobs to {args.out}")


if __name__ == "__main__":
    main()
