from pathlib import Path
import re

def clean_html(html: str) -> str:
    html = re.sub(r"<script.*?</script>", "", html, flags=re.S)
    html = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    html = re.sub(r"<[^>]+>", " ", html)
    html = re.sub(r"\s+", " ", html).strip()
    return html

html = Path("data/nist_800_63_3.html").read_text(encoding="utf-8", errors="ignore")
text = clean_html(html)

MY_DATA = [
    {
        "id": "nist-800-63-3",
        "title": "NIST SP 800-63-3 Digital Identity Guidelines (overview)",
        "text": text,
        "source": "https://pages.nist.gov/800-63-3/sp800-63-3.html"
    }
]
