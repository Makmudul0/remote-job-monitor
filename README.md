# remote-job-monitor

Collects remote job listings from the public Remote OK API and saves them in a clean csv file. I made it to check new remote jobs quickly without opening the site again and again.

## What it saves

Each row has id, position, company, location, tags, date and link. Duplicate jobs are removed and the notice row from the API is skipped.

## How to use

No extra package is needed. Only Python 3 is enough.

Save all current jobs:

```
python3 job_monitor.py --out jobs.csv
```

Save only jobs matching a word. The word is checked in title, company, tags and description:

```
python3 job_monitor.py --keyword python --out python_jobs.csv
```

Save only jobs you have not seen before. Seen job ids are kept in seen.json, so running it again gives only new jobs:

```
python3 job_monitor.py --keyword python --only-new --out new_jobs.csv
```

## Sample

sample_output.csv has a real run with the keyword python. In my test the API gave 99 jobs in total and 11 of them matched python. A second run with the new job option gave 0 jobs because all 11 were already seen.
