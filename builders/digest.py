from html import escape
from config.settings import SMTP_SUBJ

def build_txt_digest(jobs):
    lines = ["\n# " + SMTP_SUBJ + "\n"]

    for j in jobs:
        lines.append(f"""
### {j['title']}
Company: {j['company']}
Location: {j['location']}
Posted: {j['posted']}
URL: {j['url']}
---
""")

    return "\n".join(lines)


def build_html_digest(jobs: list[dict]) -> str:

    html = f"""
    <html>
    <body style="font-family:Arial,sans-serif;">

    <h2>{SMTP_SUBJ}</h2>

    <p>
        Найдено вакансий: <b>{len(jobs)}</b>
    </p>

    <hr>
    """

    for job in jobs:

        html += f"""
        <h3 style="margin-bottom:0">
            <a href="{job['url']}">
                {escape(job['title'])}
            </a>
        </h3>

        <p style="margin-top:4px;margin-bottom:4px;">
            <b>{escape(job['company'])}</b>
        </p>

        <p style="margin-top:4px;margin-bottom:4px;color:#666;">
            {escape(job.get('location', ''))}
        </p>

        <p style="margin-top:4px;">
            📅 {escape(str(job.get("posted", "")))}
        </p>

        <p>
            👥 {escape(str(job.get("applicants", "")))}
        </p>

        <hr>
        """

    html += """
    </body>
    </html>
    """

    return html
