from config.settings import KEYWORDS, BLOCK_KEYWORDS, BLOCK_COMPANIES, DEBUG


def is_valid(job):
    text = (
        job["title"] + " " +
        job["company"]
    ).lower()

    if job["company"] in BLOCK_COMPANIES:
        if DEBUG:
            print ("🔴 Company in block list: " + job["company"])
        return False

    if any(b in text for b in BLOCK_KEYWORDS):
        if DEBUG:
            print ("🔴 Blocked keyword: " + text)
        return False

    if not any(k in text for k in KEYWORDS):
        if DEBUG:
            print ("🔴 No match for keyword: " + text)
        return False

    return True