from config.settings import DEBUG
def dedupe(jobs):
    seen = set()
    result = []

    for job in jobs:
        if job["url"] in seen:
            if DEBUG:
                print ("🔴 Deduped: " + job["url"])
            continue
        seen.add(job["url"])
        result.append(job)

    return result