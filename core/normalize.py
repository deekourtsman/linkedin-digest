def normalize(job, source):
    return {
        "title": job.get("title"),
        "company": job.get("companyName"),
        "location": job.get("location"),
        "url": job.get("link", "").split("?")[0],
        "description": job.get("descriptionText", ""),
        "posted": job.get("postedAt", ""),
        "applicants": job.get("applicantsCount"),
        "summary": job.get("descriptionHtml")
    }