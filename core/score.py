from config.settings import BLOCK_KEYWORDS

def score(job):
    text = (job["title"] + " " + job["description"]).lower()
    s = 0

    if "sound designer" in text:
        s += 20
    if "game audio" in text:
        s += 18
    if "audio engineer" in text:
        s += 15
    if "wwise" in text:
        s += 15
    if "fmod" in text:
        s += 12
    if "composer" in text:
        s += 12

    if "remote" in text:
        s += 5

    if any(x in text for x in BLOCK_KEYWORDS):
        s -= 30

    return s