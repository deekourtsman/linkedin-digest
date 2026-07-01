import json

from sources.linkedin import build_linkedin_urls
from core.normalize import normalize
from core.filter import is_valid
from core.score import score
from core.dedupe import dedupe
from builders.digest import build_txt_digest, build_html_digest
from builders.email import send_digest 
from config.settings import LINKEDIN_ACTOR, LOCAL_FILE, JOB_COUNT
from core.fetch import run_actor

def main():


    urls = build_linkedin_urls()

#    run_actor(LINKEDIN_ACTOR, {
#        "urls": urls,
#        "count": JOB_COUNT
#    })

    f = open(LOCAL_FILE, "r", encoding="utf-8")
    raw=json.load(f)
    f.close()

    jobs = []

    for r in raw:
        job = normalize(r, "linkedin")

        if not is_valid(job):
            continue

        job["score"] = score(job)
        jobs.append(job)

    jobs = dedupe(jobs)
    jobs.sort(key=lambda x: x["score"], reverse=True)

    html_digest = build_html_digest(jobs)
    txt_digest = build_txt_digest(jobs)
    send_digest(html_digest)
    print(txt_digest)


if __name__ == "__main__":
    main()