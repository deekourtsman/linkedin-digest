from config.settings import KEYWORDS, COUNTRIES_EU


def build_linkedin_urls():
    urls = []

    for kw in KEYWORDS:
        for c in COUNTRIES_EU:
            url = (
                "https://www.linkedin.com/jobs/search/"
                f"?keywords={kw.replace(' ', '%20')}"
                f"&location={c}"
                "&f_WT=2"
            )
            urls.append(url)

    return urls