import argparse
import csv
import json
import urllib.request

API_URL = "https://remoteok.com/api"


def fetch_jobs():
    req = urllib.request.Request(API_URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description="Collect remote jobs into a csv file")
    parser.add_argument("--keyword", default="", help="only keep jobs matching this word")
    parser.add_argument("--out", default="jobs.csv")
    args = parser.parse_args()

    jobs = fetch_jobs()
    rows = []
    for job in jobs:
        text = (str(job.get("position", "")) + " " + str(job.get("tags", ""))).lower()
        if args.keyword and args.keyword.lower() not in text:
            continue
        rows.append({
            "id": job.get("id", ""),
            "position": job.get("position", ""),
            "company": job.get("company", ""),
            "location": job.get("location", ""),
            "tags": job.get("tags", ""),
            "date": job.get("date", ""),
            "url": job.get("url", ""),
        })

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "position", "company", "location", "tags", "date", "url"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"saved {len(rows)} jobs to {args.out}")


if __name__ == "__main__":
    main()
