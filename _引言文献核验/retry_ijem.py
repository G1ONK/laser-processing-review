import json, re, html, requests, concurrent.futures, time
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(r"D:\综述-三要素")
OUT = ROOT / "_引言文献核验"
META = json.loads((OUT / "bibliographic_metadata.json").read_text(encoding="utf-8"))
class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta = {}
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta.setdefault(key, []).append(a.get("content",""))
def clean(s):
    s = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", s, flags=re.S|re.I)
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", s))).strip()
def fetch(url):
    error = None
    for attempt in range(2):
        try:
            r = requests.get(url, timeout=30)
            if r.status_code == 200:
                return r
            error = "HTTP " + str(r.status_code)
        except Exception as e:
            error = str(e)
        if attempt == 0:
            time.sleep(1)
    raise RuntimeError(error)
def article(rec):
    doi = rec["doi"]
    u = "https://www.nature.com/articles/" + doi.split("/")[1] if doi.startswith("10.1038/") else "https://iopscience.iop.org/article/" + doi
    result = {"id":rec["id"],"doi":doi,"source_url":u}
    try:
        r=fetch(u)
        p=Parser();p.feed(r.text)
        m=p.meta
        one=lambda key: (m.get(key) or [""])[0]
        result.update(status=r.status_code, final_url=r.url, title=one("citation_title") or one("dc.title"),
                      journal=one("citation_journal_title"),authors=m.get("citation_author",[]),
                      publication_date=one("citation_publication_date"),online_date=one("citation_online_date"),
                      article_type=one("citation_article_type"),publisher_doi=one("citation_doi"))
        ab = re.search(r'<section[^>]+data-title="Abstract"[^>]*>(.*?)</section>',r.text,re.S)
        result["abstract"] = clean(ab.group(1)) if ab else clean(one("description"))
        text=clean(r.text)
        for w in ["Publisher Correction","Author Correction","Retraction"]:
            # Keep only a flag for manual follow-up; related references are not proof of a correction.
            result[w.lower().replace(" ","_")+"_mentioned"] = w in text
        (OUT / (rec["id"]+"_publisher.txt")).write_text(
            "URL: "+r.url+"\nDOI: "+doi+"\nFetched: 2026-11-23\n\n"+text,encoding="utf-8")
    except Exception as e:
        result["error"]=str(e)
    return result


records=[r for r in META["records"] if r["id"] in ["C03","C04","C05","D02","D03","D04"]]
results=list(concurrent.futures.ThreadPoolExecutor(max_workers=3).map(article,records))
old=json.loads((OUT/"publisher_verification.json").read_text(encoding="utf-8"))
updates={r["id"]:r for r in results if not r.get("error")}
new=[updates.get(r["id"],r) for r in old]
(OUT/"publisher_verification.json").write_text(json.dumps(new,ensure_ascii=False,indent=2),encoding="utf-8")
for r in results:print(json.dumps(r,ensure_ascii=False),flush=True)
