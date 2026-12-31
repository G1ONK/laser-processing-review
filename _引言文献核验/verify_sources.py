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

articles=list(concurrent.futures.ThreadPoolExecutor(max_workers=4).map(article,META["records"]))
(OUT/"publisher_verification.json").write_text(json.dumps(articles,ensure_ascii=False,indent=2),encoding="utf-8")
for x in articles:
    print(json.dumps({k:x.get(k) for k in ["id","title","article_type","online_date","publication_date","error"]},ensure_ascii=False),flush=True)
urls=[
("Nature","https://www.nature.com/nature/journal-impact"),
("Nature Materials","https://www.nature.com/nmat/journal-impact"),
("Nature Photonics","https://www.nature.com/nphoton/journal-impact"),
("Nature Nanotechnology","https://www.nature.com/nnano/journal-impact"),
("Nature Electronics","https://www.nature.com/natelectron/journal-impact"),
("Nature Communications","https://www.nature.com/ncomms/journal-impact"),
("Light: Science & Applications","https://www.nature.com/lsa/about"),
("International Journal of Extreme Manufacturing","https://iopscience.iop.org/journal/2631-7990"),
("Nature Reviews Materials","https://www.nature.com/natrevmats/journal-impact"),
("Nature Reviews Physics","https://www.nature.com/natrevphys/journal-impact"),
("Nature Reviews Methods Primers","https://www.nature.com/nrmp/journal-impact")]
def metric(item):
    name,u=item
    d={"journal":name,"url":u,"checked":"2026-11-23"}
    try:
        r=fetch(u);t=clean(r.text)
        m=re.search(r"Journal Impact Factor:\s*([0-9.]+)\s*\((20\d\d)\)",t)
        if m:d.update(jif=float(m[1]),metric_year=int(m[2]),evidence=t[max(0,m.start()-50):m.end()+100])
        else:
            m=re.search(r"Impact factor\s*([0-9.]+)",t,re.I)
            if m:d.update(jif=float(m[1]),metric_year=None,evidence=t[max(0,m.start()-80):m.end()+160])
        (OUT/(re.sub(r"[^a-zA-Z]","_",name)+"_metrics.txt")).write_text("URL: "+u+"\n"+t,encoding="utf-8")
    except Exception as e:d["error"]=str(e)
    return d
metrics=list(concurrent.futures.ThreadPoolExecutor(max_workers=4).map(metric,urls))
(OUT/"journal_metrics.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2),encoding="utf-8")
print("METRICS",json.dumps(metrics,ensure_ascii=False),flush=True)

